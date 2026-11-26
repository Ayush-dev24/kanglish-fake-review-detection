"""Start the private research application on loopback."""
import argparse
import json
import socket
import sys
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8000, choices=range(1,65536), metavar='PORT')
    args = parser.parse_args()
    manifest = json.loads((ROOT/'backend/MODEL_MANIFEST.json').read_text())
    for name, expected in manifest['dependencies'].items():
        try:
            installed = metadata.version(name)
        except metadata.PackageNotFoundError:
            installed = 'missing'
        if installed != expected:
            parser.exit(2, f'{name} requires {expected}, found {installed}. Install backend/requirements.txt in this interpreter.\n')
    import uvicorn
    sys.path.insert(0,str(ROOT/'backend'))
    from api import app
    with socket.socket() as listener:
        if hasattr(socket,'SO_EXCLUSIVEADDRUSE'):
            listener.setsockopt(socket.SOL_SOCKET,socket.SO_EXCLUSIVEADDRUSE,1)
        try:
            listener.bind(('127.0.0.1',args.port))
        except OSError:
            parser.exit(2, f'Cannot bind loopback port {args.port}. Choose another with --port.\n')
        server=uvicorn.Server(uvicorn.Config(app,access_log=False,log_level='info'))
        print(f'Open http://127.0.0.1:{args.port}/  (Ctrl+C to stop)',flush=True)
        server.run(sockets=[listener])
        return 0 if server.started else 1

if __name__=='__main__':
    sys.exit(main())
