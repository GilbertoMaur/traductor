import http.server,sys,os
os.chdir('/mnt/project-files/traductor/web')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):return super().translate_path(p.replace('/traductor/','/',1))
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
