"""Exercise the actual local server in a child process and collect browser evidence."""
import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

root=Path(__file__).resolve().parents[1]
original=len(sys.argv)>1 and sys.argv[1]=='--historical'
if original:
    root=root.parents[1]/'app'
    port=8000
else:
    with socket.socket() as probe:
        probe.bind(('127.0.0.1',0))
        port=probe.getsockname()[1]
url=f'http://127.0.0.1:{port}/'
env={**os.environ,'APP_URL':url,'PYTHONUTF8':'1'}
cmd=[sys.executable,'-m','uvicorn','api:app','--host','127.0.0.1','--port',str(port),'--no-access-log'] if original else [sys.executable,root/'launch.py','--port',str(port)]
server=subprocess.Popen(cmd,cwd=root/'backend',env=env)
try:
    for _ in range(180):
        if server.poll() is not None:raise RuntimeError('Server stopped before readiness')
        try:
            with urllib.request.urlopen(url+'health', timeout=1) as response:
                if response.status==200:break
        except OSError:time.sleep(.5)
    else:raise RuntimeError('Readiness timed out')
    for name in (['test_browser.py'] if original else ['test_browser.py','browser_regression.py','capture_screenshots.py']):
        proc=subprocess.run([sys.executable,root/'tests'/name],env=env,capture_output=True,text=True,encoding='utf8',errors='replace',timeout=220)
        print(proc.stdout,proc.stderr,flush=True)
        if proc.returncode or (name=='test_browser.py' and '9 passed, 0 failed' not in proc.stdout):
            raise RuntimeError(name+' failed')
finally:
    server.terminate()
    server.wait(timeout=15)

