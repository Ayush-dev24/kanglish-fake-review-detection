"""Windows integration checks. Run with the interpreter that owns the pinned dependencies."""
import ctypes
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
@unittest.skipUnless(os.name=='nt','Windows launchers')
class Launchers(unittest.TestCase):
    def commands(self,port):
        return [
            ['cmd.exe','/d','/c','call',str(ROOT/'start_app.bat'),'--port',str(port)],
            ['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(ROOT/'start_app.ps1'),'--port',str(port)]
        ]
    def env(self):
        return {**os.environ,'PATH':str(Path(sys.executable).parent)+os.pathsep+os.environ['PATH']}
    def test_conflict(self):
        with socket.socket() as busy:
            busy.bind(('127.0.0.1',0));busy.listen()
            for cmd in self.commands(busy.getsockname()[1]):
                result=subprocess.run(cmd,cwd=tempfile.gettempdir(),env=self.env(),capture_output=True,text=True,timeout=60)
                self.assertNotEqual(result.returncode,0)
                self.assertIn('Cannot bind',result.stderr)
    def test_start_and_shutdown(self):
        # Console control events target only the process group created here.
        kernel=ctypes.windll.kernel32
        if not kernel.GetConsoleCP():kernel.AllocConsole()
        with socket.socket() as probe:
            probe.bind(('127.0.0.1',0));port=probe.getsockname()[1]
        for cmd in self.commands(port):
            with self.subTest(launcher=Path(cmd[0]).stem),tempfile.TemporaryFile() as log:
                proc=subprocess.Popen(cmd,env=self.env(),cwd=tempfile.gettempdir(),stdout=log,stderr=log,
                                      creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
                try:
                    for _ in range(120):
                        if proc.poll() is not None:self.fail('Launcher stopped before readiness')
                        try:
                            with urlopen(f'http://127.0.0.1:{port}/health',timeout=1) as response:
                                self.assertEqual(json.load(response)['status'],'ready')
                            break
                        except OSError:time.sleep(.25)
                    else:self.fail('Readiness timed out')
                    os.kill(proc.pid,signal.CTRL_BREAK_EVENT)
                    for _ in range(80):
                        log.seek(0)
                        if b'Application shutdown complete' in log.read():break
                        time.sleep(.25)
                    else:self.fail('No graceful ASGI shutdown observed')
                finally:
                    if proc.poll() is None:
                        subprocess.run(['taskkill','/T','/F','/PID',str(proc.pid)],capture_output=True)
                    proc.wait(timeout=15)

