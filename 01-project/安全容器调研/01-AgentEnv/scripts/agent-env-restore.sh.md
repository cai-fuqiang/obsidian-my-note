```sh
TMP_ARR=(image-cache  logs  overlaybd  persisted-sandboxes  snapshot-local-cache  snapshot-store  template-builds)


systemctl stop aenv
for DIR in ${TMP_ARR[@]}
do
	echo rm -rf $DIR
	rm -rf /var/lib/aenv/${DIR}
done
systemctl start aenv
```

