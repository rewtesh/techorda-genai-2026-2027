import json, os, subprocess, sys, threading, time
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = Path(__file__).resolve().parent
PYTHON = Path(sys.executable)
job = {'running':False, 'output':'', 'code':None}
lock = threading.Lock()

def run(args):
    try:
        env = dict(os.environ, PYTHONIOENCODING='utf-8', HF_HUB_DISABLE_PROGRESS_BARS='1', HF_HUB_DISABLE_SYMLINKS_WARNING='1', HF_HUB_OFFLINE='1', PYTHONWARNINGS='ignore')
        proc = subprocess.Popen([str(PYTHON), '-u', str(ROOT/'rag.py'), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', env=env, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        for line in proc.stdout:
            with lock: job['output'] += line
        code=proc.wait()
        with lock: job.update(running=False, code=code)
    except Exception as e:
        with lock: job.update(running=False, code=-1, output=str(e))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/':
            data=(Path(__file__).parent/'demo.html').read_bytes(); typ='text/html; charset=utf-8'
        elif self.path=='/files':
            data=json.dumps({name:(ROOT/name).read_text(encoding='utf-8') for name in ['project.md','rag.py','data/documents.json','README.md']}).encode();typ='application/json'
        elif self.path=='/status':
            with lock: data=json.dumps(job).encode()
            typ='application/json'
        else: self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type',typ);self.end_headers();self.wfile.write(data)
    def do_POST(self):
        if self.path!='/run': self.send_error(404);return
        req=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        command=req.get('command'); question=req.get('question','')
        if command=='ingest': args=['ingest']
        elif command=='ask' and isinstance(question,str) and 0<len(question)<500: args=['ask',question,'--local','--top-k','1']
        else: self.send_error(400);return
        with lock:
            if job['running']: self.send_error(409);return
            job.update(running=True,output='',code=None)
        threading.Thread(target=run,args=(args,),daemon=True).start()
        self.send_response(200);self.end_headers();self.wfile.write(b'{}')
    def log_message(self,*args): pass

ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()

