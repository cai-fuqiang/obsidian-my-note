```sh
#!/bin/bash

check() {
    [[ $hostonly ]] && return 1
    return 0
}

depends() {
    echo nfs
}

installkernel() {
    instmods overlay
}

install() {
    inst_hook pre-pivot 90 "$moddir/nfs-overlay.sh"
}
```