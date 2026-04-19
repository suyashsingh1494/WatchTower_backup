import http.server
import socketserver
import socket
import qrcode
import os
import json
import re

PORT = 8080
DIRECTORY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wiki")

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

class FleetHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_POST(self):
        """Handle incoming updates from the Wiki (e.g. checkbox clicks)"""
        if self.path == "/update_kanban":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            task_text = data.get("task")
            is_checked = data.get("checked")
            
            if task_text:
                self.update_kanban_file(task_text, is_checked)
                
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode())
        else:
            self.send_error(404)

    def update_kanban_file(self, task_text, is_checked):
        kanban_path = os.path.join(os.path.dirname(DIRECTORY), "agile", "KANBAN.md")
        if not os.path.exists(kanban_path):
            return

        with open(kanban_path, "r") as f:
            lines = f.readlines()

        new_lines = []
        target_mark = "[x]" if is_checked else "[ ]"
        old_mark = "[ ]" if is_checked else "[x]"
        
        for line in lines:
            if task_text in line and old_mark in line:
                new_line = line.replace(old_mark, target_mark)
                new_lines.append(new_line)
            else:
                new_lines.append(line)

        with open(kanban_path, "w") as f:
            f.writelines(new_lines)
            
        # Re-trigger wiki build to sync
        try:
            from utils.wiki_builder import build_wiki
            build_wiki()
        except Exception as e:
            print(f"Error rebuilding wiki: {e}")

def run_server():
    ip = get_local_ip()
    url = f"http://{ip}:{PORT}"
    
    print("\n" + "="*50)
    print("🚀 FLEET COMMAND INTERACTIVE WIKI")
    print("="*50)
    print(f"\nDesktop URL: http://localhost:{PORT}")
    print(f"Mobile URL:  {url}")
    print("\nScan the QR code printed below or use the image in 'wiki/mobile_access_qr.png'")
    
    qr = qrcode.QRCode()
    qr.add_data(url)
    qr.print_ascii()
    
    print("\n" + "="*50)
    print("Press Ctrl+C to stop the server")
    print("="*50 + "\n")

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), FleetHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server...")
            httpd.shutdown()

if __name__ == "__main__":
    run_server()
