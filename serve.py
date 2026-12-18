import http.server, socketserver, os, sys
os.chdir('/home/rilfather/apps/ripitlabs')
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
httpd = socketserver.TCPServer(('0.0.0.0', 8080), Handler)
httpd.serve_forever()
