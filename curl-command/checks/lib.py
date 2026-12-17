"""Run HTTPie from this copy, with its own settings folder, and without reading the user's."""
import os, subprocess, sys, tempfile
HOME = tempfile.mkdtemp()
ENV = {'PATH': os.environ['PATH'], 'HOME': HOME, 'HTTPIE_CONFIG_DIR': HOME, 'LANG': 'en_US.UTF-8', 'LC_ALL': 'en_US.UTF-8', 'PYTHONPATH': os.getcwd()}
def http(*args, stdin=None):
    flags = [] if stdin is not None else ['--ignore-stdin']
    r = subprocess.run([sys.executable, '-m', 'httpie', *flags, *args], env=ENV, input=stdin, capture_output=True, timeout=60)
    return r.returncode, r.stdout, r.stderr
failed = []
def same(name, got, want):
    print(('ok    ' if got == want else 'FAIL  ') + name)
    if got != want:
        print('  got ', got, '\n  want', want); failed.append(name)
def done():
    print(f'{len(failed)} failed'); sys.exit(bool(failed))
