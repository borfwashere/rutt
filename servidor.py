import os
import socket
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = 8766
ROOT = os.path.dirname(os.path.abspath(__file__))

os.chdir(ROOT)


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


class Handler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


class Server(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    try:
        httpd = Server(("0.0.0.0", PORT), Handler)
    except OSError as exc:
        print("El puerto %d esta ocupado: %s" % (PORT, exc))
        print("Cierra la ventana del servidor que ya esta corriendo y reintenta.")
        try:
            input("Enter para salir...")
        except EOFError:
            pass
        return

    print("Escritorio: http://127.0.0.1:%d/index.html" % PORT, flush=True)
    print("Red local:  http://%s:%d/" % (lan_ip(), PORT), flush=True)
    print("Cierra esta ventana para liberar el puerto %d." % PORT, flush=True)

    if "--no-open" not in sys.argv:
        threading.Timer(0.4, lambda: webbrowser.open("http://127.0.0.1:%d/index.html" % PORT)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        print("Servidor detenido. Puerto liberado.", flush=True)


if __name__ == "__main__":
    main()
