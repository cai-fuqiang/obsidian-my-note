import hashlib
import json
import socket
import time
import urllib.request
from pathlib import Path

settings = json.loads(Path('.obsidian/plugins/share-note/data.json').read_text())
expected = 'https://39.107.100.184:3001'
assert settings['server'] == expected, settings['server']
print('plugin server:', settings['server'])
nonce = str(int(time.time() * 1000))
headers = {
    'x-sharenote-id': settings['uid'],
    'x-sharenote-key': hashlib.sha256((nonce + settings['apiKey']).encode()).hexdigest(),
    'x-sharenote-nonce': nonce,
    'x-sharenote-version': '1.5.5',
    'Content-Type': 'application/json',
}
request = urllib.request.Request(
    expected + '/v1/file/check-files',
    data=json.dumps({'files': []}).encode(),
    headers=headers,
    method='POST',
)
with urllib.request.urlopen(request, timeout=15) as response:
    payload = json.load(response)
    assert response.status == 200
    assert payload['success'] is True
    assert payload['css']['url'].startswith(expected + '/css/')
    print('authenticated API:', response.status, 'success:', payload['success'])
    print('generated CSS base:', payload['css']['url'].rsplit('/css/', 1)[0])
with urllib.request.urlopen(expected + '/ltui2o90', timeout=15) as response:
    page = response.read().decode()
    assert response.status == 200
    assert "id='encrypted-data'" in page
    print('existing encrypted note:', response.status, 'encrypted payload present')
try:
    connection = socket.create_connection(('39.107.100.184', 3000), timeout=4)
except OSError as error:
    print('old public HTTP 3000: inaccessible as expected:', type(error).__name__)
else:
    connection.close()
    raise AssertionError('old public HTTP 3000 is still accessible')
