import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
URL = 'http://never.invalid/foo'
JSON = " \\\n  -H 'Accept: application/json, */*;q=0.5' \\\n  -H 'Content-Type: application/json'"
def curl(name, args, want, stdin=None):
    code, out, err = http('--curl', *args, stdin=stdin)
    same(name, (code, out.decode()), (0, want + '\n'))
    return err.decode()
curl('a plain request', [URL, 'q==a b'], f"curl '{URL}?q=a+b'")
curl('json', ['PUT', URL, "name=it's", 'n:=1'], f"curl -X PUT {URL}{JSON} \\\n  -d '{{\"name\": \"it'\\''s\", \"n\": 1}}'")
curl('a form', ['-f', URL, 'a=1', 'b=2'], f"curl {URL} -d 'a=1&b=2'")
open(os.path.join(HOME, 'a.txt'), 'w').write('x')
curl('files', ['-f', URL, f'f@{HOME}/a.txt', 'a=<;'], f"curl {URL} \\\n  -F 'f=@{HOME}/a.txt;type=text/plain' \\\n  --form-string 'a=<;'")
curl('stdin', [URL], f"curl {URL}{JSON} \\\n  -d '{{\"a\":1}}'", b'{"a":1}')
curl('method, headers', ['DELETE', URL, 'X-A:1'], f"curl -X DELETE {URL} -H 'X-A: 1'")
curl('connection options', ['--follow', '--verify=no', '--timeout=5', URL], f'curl {URL} -L --connect-timeout 5 -k')
note = curl('a password', ['-a', 'me:pw', URL], f'curl {URL} -u me:pw')
same('the reminder about credentials', 'contains your credentials' in note, True)
session = os.path.join(HOME, 's.json')
http('--offline', f'--session={session}', '-a', 'me:pw', URL, 'X-A:1')
before = open(session).read()
curl('a session', [f'--session={session}', URL, 'X-B:2'], f"curl {URL} -u me:pw -H 'X-A: 1' -H 'X-B: 2'")
same('the session file is not changed', open(session).read(), before)
out = os.path.join(HOME, 'keep.txt'); open(out, 'w').write('keep')
http('--curl', '-o', out, URL)
same('an output file is not changed', open(out).read(), 'keep')
same('--compress is refused', http('--curl', '--compress', URL, 'a=b')[0], 1)
done()
