# Runs the demo on your Wi-Fi over https:  python start.py
import functools, http.server, os, socket, ssl, webbrowser
here = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):  # only the page and logo are shared, never the key
        if self.path.split('?')[0] not in ('/', '/index.html', '/logo.png'):
            self.send_error(404)
            return None
        return super().send_head()

probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    probe.connect(('8.8.8.8', 80))
    ip = probe.getsockname()[0]
except OSError:
    ip = '127.0.0.1'
    print('No network found. Connect to Wi-Fi and run this again.')
server = http.server.ThreadingHTTPServer(('0.0.0.0', 8443), functools.partial(Handler, directory=here))
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(os.path.join(here, 'demo-cert.pem'), os.path.join(here, 'demo-key.pem'))
server.socket = context.wrap_socket(server.socket, server_side=True, do_handshake_on_connect=False)
url = f'https://{ip}:8443/'
print('Open on this laptop:', url, '(press Ctrl+C to stop)')
webbrowser.open(url)
server.serve_forever()
