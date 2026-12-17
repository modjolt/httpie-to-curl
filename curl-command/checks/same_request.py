"""Send each request with HTTPie and with the printed curl command to a server in this script, and compare what arrives."""
import os, re, socket, subprocess, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
server = socket.create_server(('127.0.0.1', 0)); arrived = []
def serve():
    while True:
        c, _ = server.accept(); c.settimeout(5); d = b''
        while b'\r\n\r\n' not in d: d += c.recv(65536)
        head, body = d.split(b'\r\n\r\n', 1); length = re.search(rb'(?i)content-length: (\d+)', head)
        while length and len(body) < int(length[1]): body += c.recv(65536)
        arrived.append((head, body)); c.sendall(b'HTTP/1.1 200 OK\r\nContent-Length: 0\r\nConnection: close\r\n\r\n'); c.close()
threading.Thread(target=serve, daemon=True).start()
def plain(head, body):
    line, *rest = head.decode('latin1').split('\r\n')
    headers = [(k.lower(), v.strip()) for k, v in (h.split(':', 1) for h in rest)]
    boundary = re.search('boundary=(.*)', dict(headers).get('content-type', ''))
    if boundary:
        body = re.sub(rb'-*' + boundary[1].encode() + rb'(--)?(\r\n)?', b'|', body)
        headers = [(k, 'multipart' if k == 'content-type' else v) for k, v in headers]
    skip = {'user-agent', 'accept-encoding', 'connection', 'content-length'}
    return line, sorted((k, v.replace('; charset=utf-8', '')) for k, v in headers if k not in skip), body
url = 'http://127.0.0.1:%d/a' % server.getsockname()[1]
open(os.path.join(HOME, 'my file;1.bin'), 'wb').write(bytes(range(256)))
FILE = os.path.join(HOME, 'my file;1.bin')
for args in [
    [url, 'a==b c', 'd==é'], ['POST', url], ['HEAD', url], ['DELETE', url, 'a=b'],
    [url, "a=it's \"x\" $HOME `id` \\n !", 'b:=[1,null]', 'c=שלום'],
    ['--form', url, 'a=1 2', 'b=é&='], ['--form', url, f'f@{FILE}', 'a=<x', 'b=1;type=z'],
    ['POST', url, f'@{FILE}'], ['--raw', '@x\n', url], ['-a', 'ü:p:$q', url],
    [url, 'X;', 'Y:1', 'Y:2', 'Cookie:a=b', 'Host:h.example'], [url, 'Accept:', 'User-Agent:'],
]:
    command = http('--curl', *args)[1].decode()
    arrived.clear(); http(*args); want = [plain(*r) for r in arrived]
    arrived.clear(); subprocess.run(['sh', '-c', command], env=ENV, capture_output=True, timeout=60)
    same(' '.join(a.replace(url, 'URL').replace(HOME, '') for a in args), [plain(*r) for r in arrived], want or 'a request')
done()
