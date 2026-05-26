import http.server
import socketserver

PORT = 8000

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

with socketserver.TCPServer(("", PORT), RequestHandler) as httpd:
    print(f"Servidor en http://localhost:{PORT}")
    print("Abre index.html desde el navegador o visita la URL para usar la aplicación.")
    httpd.serve_forever()
