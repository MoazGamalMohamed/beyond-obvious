import http.server,sys,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory='/home/user/anim')).serve_forever()
