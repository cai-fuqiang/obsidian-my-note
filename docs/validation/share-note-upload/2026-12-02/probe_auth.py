import hashlib
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

settings = json.loads(Path('.obsidian/plugins/share-note/data.json').read_text())
nonce = str(int(time.time() * 1000))
headers = {
    'x-sharenote-id': settings['uid'],
    'x-sharenote-key': hashlib.sha256((nonce + settings['apiKey']).encode()).hexdigest(),
    'x-sharenote-nonce': nonce,
    'x-sharenote-version': '1.5.5',
    'Content-Type': 'application/json',
}
request = urllib.request.Request(
    'http://39.107.100.184:3000/v1/file/check-files',
    data=json.dumps({'files': []}).encode(),
    headers=headers,
    method='POST',
)
try:
    with urllib.request.urlopen(request, timeout=10) as response:
        print('status:', response.status)
        print('message:', response.headers.get('message'))
        print('body:', response.read().decode()[:1000])
except urllib.error.HTTPError as error:
    print('status:', error.code)
    print('message:', error.headers.get('message'))
    print('body:', error.read().decode()[:1000])
    raise SystemExit(1)
