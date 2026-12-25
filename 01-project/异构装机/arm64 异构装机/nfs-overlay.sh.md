```sh
#!/bin/sh
# Mount an overlayfs root over an NFS root using a tmpfs upper/work area.
#
# Kernel command line:
#   rd.nfs.overlay=0|1        enable/disable (default: enabled for nfs/nfs4 roots)
#   rd.nfs.overlay.size=2G    tmpfs size for upper/work (default: tmpfs default)
#   rd.nfs.overlay.rw=/a:/b   NFS directories exposed rw (persistent writes);
#                             uses a read-write NFS root, or a separate rw
#                             mount of server:/root/a if the root export is ro

type getarg > /dev/null 2>&1 || . /lib/dracut-lib.sh

nfs_rw_options() {
    local opts="$1" out="" tok oldifs
    oldifs="$IFS"
    IFS=','
    for tok in $opts; do
        case "$tok" in
            vers=* | nfsvers=* | minorversion=* | proto=* | tcp | udp | port=* | \
                addr=* | clientaddr=* | mountport=* | mountproto=* | mounthost=* | sec=* | timeo=* | \
                retrans=* | rsize=* | wsize=* | hard | soft | nolock | lock | \
                local_lock=* | noresvport | resvport)
                out="${out:+$out,}$tok"
                ;;
        esac
    done
    IFS="$oldifs"
    printf 'rw%s' "${out:+,$out}"
}

nfs_overlay_run() {
    local NEWROOT="${NEWROOT:-/sysroot}"
    local dev mp fs opts rest rootfs rootdev rootopts
    local rwlist size p rel src dst srcdev oldifs
    local remounted_rw=0 root_rw=0

    getargbool 1 rd.nfs.overlay || return 0

    rootfs=""
    rootdev=""
    rootopts=""
    while read -r dev mp fs opts rest; do
        if [ "$mp" = "$NEWROOT" ]; then
            rootdev="$dev"
            rootfs="$fs"
            rootopts="$opts"
            break
        fi
    done < /proc/mounts

    case "$rootfs" in
        nfs | nfs4) ;;
        *) return 0 ;;
    esac

    # Already applied.
    ismounted /run/nfs-overlay && return 0

    rwlist=$(getarg rd.nfs.overlay.rw)
    size=$(getarg rd.nfs.overlay.size)

    case ",$rootopts," in
        *,rw,*) root_rw=1 ;;
    esac

    # Persistent writable paths need a read-write NFS mount.  If the NFS root
    # was mounted ro, try remounting it rw first; if the export is ro, fall
    # back to a separate rw mount of each requested subpath below.
    if [ -n "$rwlist" ] && [ "$root_rw" = 0 ]; then
        if mount -t "$rootfs" -o remount,rw "$NEWROOT" 2>/dev/null; then
            remounted_rw=1
            root_rw=1
            info "nfs-overlay: remounted NFS root rw for $rwlist"
        else
            info "nfs-overlay: NFS root is read-only; persistent dirs will use separate rw mounts"
        fi
    fi

    mount --make-rprivate "$NEWROOT" 2>/dev/null || :
    mkdir -p /run/rootfsbase
    if ! ismounted /run/rootfsbase; then
        if ! mount --bind "$NEWROOT" /run/rootfsbase; then
            warn "nfs-overlay: failed to bind $NEWROOT to /run/rootfsbase"
            [ "$remounted_rw" = 1 ] && mount -o remount,ro "$NEWROOT" 2>/dev/null
            return 0
        fi
    fi
    mount --make-rprivate /run/rootfsbase 2>/dev/null || :

    mkdir -p /run/nfs-overlay
    if ! mount -t tmpfs -o "mode=0755${size:+,size=$size}" tmpfs /run/nfs-overlay; then
        warn "nfs-overlay: failed to mount tmpfs for overlay upper"
        umount /run/rootfsbase 2>/dev/null
        [ "$remounted_rw" = 1 ] && mount -o remount,ro "$NEWROOT" 2>/dev/null
        return 0
    fi
    mkdir -p /run/nfs-overlay/upper /run/nfs-overlay/work

    load_fstype overlay
    if ! mount -t overlay overlay \
        -o "lowerdir=/run/rootfsbase,upperdir=/run/nfs-overlay/upper,workdir=/run/nfs-overlay/work" \
        "$NEWROOT"; then
        warn "nfs-overlay: failed to mount overlayfs; using NFS root as-is"
        umount /run/nfs-overlay 2>/dev/null
        umount /run/rootfsbase 2>/dev/null
        [ "$remounted_rw" = 1 ] && mount -o remount,ro "$NEWROOT" 2>/dev/null
        return 0
    fi

    info "nfs-overlay: overlayfs mounted on $NEWROOT with tmpfs upper"

    # Bind-mount selected NFS paths over the overlay so that writes to them
    # go directly to the NFS export and persist.
    oldifs="$IFS"
    if [ -n "$rwlist" ]; then
        IFS=':,'
        for p in $rwlist; do
            IFS="$oldifs"
            case "$p" in
                /*) ;;
                *)
                    warn "nfs-overlay: ignoring invalid rw path '$p'"
                    continue
                    ;;
            esac
            case "/$p/" in
                */../*)
                    warn "nfs-overlay: ignoring rw path containing '..': $p"
                    continue
                    ;;
            esac
            rel="${p#/}"
            [ -n "$rel" ] || continue
            dst="$NEWROOT/$rel"
            [ -e "$dst" ] || mkdir -p "$dst"

            if [ "$root_rw" = 1 ]; then
                src="/run/rootfsbase/$rel"
                if [ ! -e "$src" ]; then
                    warn "nfs-overlay: rw path does not exist on NFS root: $p"
                    continue
                fi
                if mount --bind "$src" "$dst"; then
                    info "nfs-overlay: $p is bind-mounted from NFS root (rw)"
                else
                    warn "nfs-overlay: failed to bind-mount $p from NFS root"
                fi
            else
                src="/run/nfs-rw/$rel"
                mkdir -p "$src"
                case "$rootdev" in
                    */) srcdev="${rootdev}${rel}" ;;
                    *) srcdev="${rootdev}/${rel}" ;;
                esac
                if mount -t "$rootfs" -o "$(nfs_rw_options "$rootopts")" "$srcdev" "$src" 2>/dev/null; then
                    if mount --bind "$src" "$dst"; then
                        info "nfs-overlay: $p is mounted rw from NFS ($srcdev)"
                    else
                        warn "nfs-overlay: failed to bind-mount $p from $srcdev"
                    fi
                else
                    warn "nfs-overlay: cannot mount $p read-write from NFS; leaving it on overlay"
                fi
            fi
        done
        IFS="$oldifs"
    fi

    return 0
}

nfs_overlay_run
```