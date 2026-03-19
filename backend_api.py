import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from pipeline import OrchestrationPipeline

def _load_env():
    """Lightweight pure-python .env loader."""
    try:
         if os.path.exists(".env"):
              with open(".env", "r") as f:
                   for line in f:
                        clean_line = line.strip()
                        if clean_line and not clean_line.startswith("#"):
                             if "=" in clean_line:
                                  k, v = clean_line.split("=", 1)
                                  os.environ[k.strip()] = v.strip()
    except Exception:
         pass

_load_env()

# Initialize Singleton Pipeline
pipeline = OrchestrationPipeline()

class PipelineRequestHandler(BaseHTTPRequestHandler):
    
    def do_OPTIONS(self):
        """Enable CORS preflight requests."""
        self.send_response(200, "ok")
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        
    def do_POST(self):
        """Handles POST /run query execution workflow."""
        if self.path == '/run':
             content_length = int(self.headers.get('Content-Length', 0))
             if content_length == 0:
                  self._send_error(400, "Empty Body")
                  return
                  
             body = self.rfile.read(content_length)
             try:
                  data = json.loads(body)
             except Exception:
                  self._send_error(400, "Invalid JSON")
                  return
                  
             query = data.get("query", "")
             
             # Execute 10-step Orchestration Pipeline
             state = pipeline.run(query, debug=True)
             
             # Return response dictionary
             self.send_response(200)
             self.send_header('Content-Type', 'application/json')
             self.send_header('Access-Control-Allow-Origin', '*') # CORS Support
             self.end_headers()
             self.wfile.write(json.dumps(state).encode('utf-8'))
        else:
             self._send_error(404, "Not Found")
             
    def _send_error(self, code: int, message: str):
         self.send_response(code)
         self.send_header('Content-Type', 'application/json')
         self.send_header('Access-Control-Allow-Origin', '*')
         self.end_headers()
         self.wfile.write(json.dumps({"error": message}).encode('utf-8'))

def run_server():
    server = HTTPServer(('localhost', 8000), PipelineRequestHandler)
    print("Backend API running on http://localhost:8000")
    try:
         server.serve_forever()
    except KeyboardInterrupt:
         pass

if __name__ == '__main__':
    run_server()

