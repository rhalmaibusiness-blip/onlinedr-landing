import http.server
import socketserver
import os
import webbrowser
import threading

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def start_server():
    # Keresünk egy szabad portot 8000-től kezdve
    port = PORT
    httpd = None
    
    while port < 8100:
        try:
            httpd = socketserver.TCPServer(("", port), Handler)
            break
        except OSError:
            port += 1
            
    if httpd is None:
        print("Nem található szabad port.")
        return

    url = f"http://localhost:{port}"
    print(f"A weboldal fut a következő címen: {url}")
    print("A leállításhoz nyomj Ctrl+C -t a terminálban.")
    
    # Megnyitjuk a böngészőt 1 másodperces késleltetéssel (hogy a szerver biztosan elinduljon)
    def open_browser():
        webbrowser.open_new_tab(url)
        
    threading.Timer(0.5, open_browser).start()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nSzerver leállítva.")

if __name__ == "__main__":
    start_server()
