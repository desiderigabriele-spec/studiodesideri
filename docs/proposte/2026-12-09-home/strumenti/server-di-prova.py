# Server di prova, solo per noi: come un server vero risponde alle richieste «a pezzi» (Range), serve più richieste
# insieme e può rallentare la rete, anche a metà filmato.
# uso: python3 server-di-prova.py <cartella della proposta>   poi http://localhost:8791/
# rallentare: aprire http://localhost:8791/__rete?mbit=2.5   (0 = nessun limite)
import os, re, sys, time, threading
RETE={'mbit':0}   # 0 = nessun limite; si cambia con /__rete?mbit=2.5
LOCK=threading.Lock(); GETTONI={'t':time.time(),'n':0.0}
def aspetta(n):
    # un solo secchio per tutte le richieste: la banda è una sola
    while True:
        m=RETE['mbit']
        if not m: return
        with LOCK:
            ora=time.time(); GETTONI['n']=min(m*1e6/8*0.25, GETTONI['n']+(ora-GETTONI['t'])*m*1e6/8); GETTONI['t']=ora
            if GETTONI['n']>=n: GETTONI['n']-=n; return
        time.sleep(0.01)
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
class H(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.startswith('/__rete'):
            RETE['mbit']=float(self.path.split('=')[1]); self.send_response(200); self.send_header('Content-Length','2'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(b'ok'); return
        return super().do_GET()
    def send_head(self):
        p = self.translate_path(self.path)
        if os.path.isdir(p): p = os.path.join(p, 'index.html')
        if not os.path.isfile(p): self.send_error(404); return None
        n = os.path.getsize(p); r = self.headers.get('Range'); f = open(p, 'rb')
        m = re.match(r'bytes=(\d*)-(\d*)', r or '')
        if m and (m.group(1) or m.group(2)):
            a = int(m.group(1)) if m.group(1) else n - int(m.group(2)); b = int(m.group(2)) if m.group(1) and m.group(2) else n - 1
            b = min(b, n - 1); f.seek(a); self.resto = b - a + 1
            self.send_response(206); self.send_header('Content-Range', f'bytes {a}-{b}/{n}')
        else:
            self.resto = n; self.send_response(200)
        self.send_header('Content-Type', self.guess_type(p)); self.send_header('Content-Length', str(self.resto))
        self.send_header('Accept-Ranges', 'bytes'); self.send_header('Cache-Control', 'no-store'); self.end_headers()
        if os.environ.get('LOG') and p.endswith('.mp4'): sys.stderr.write(f'{os.path.basename(p)} {r}\n'); sys.stderr.flush()
        return f
    def copyfile(self, src, out):
        left = self.resto
        try:
            while left > 0:
                d = src.read(min(4096, left)); aspetta(len(d))
                if not d: break
                out.write(d); left -= len(d)
        except (BrokenPipeError, ConnectionResetError): pass
os.chdir(sys.argv[1]); ThreadingHTTPServer(('127.0.0.1', 8791), H).serve_forever()
