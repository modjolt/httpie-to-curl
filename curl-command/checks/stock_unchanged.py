import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
code, out, err = http('--offline', '-a', 'me:pw', 'PUT', 'http://never.invalid/foo', 'a=1', 'X-A:1')
text = out.decode().replace('\r\n', '\n')
same('--offline prints the request as before', (code, text.split('\n')[0], 'Authorization: Basic bWU6cHc=' in text, text.rstrip().endswith('{"a": "1"}'), 'curl' in text), (0, 'PUT /foo HTTP/1.1', True, True, False))
same('--version', http('--version')[0], 0)
same('an unknown option is still an error', http('--nope', 'http://never.invalid/')[0], 1)
done()
