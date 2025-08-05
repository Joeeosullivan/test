from http.server import BaseHTTPRequestHandler

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Fresh Start - Mind The Delay</title>
        </head>
        <body>
            <h1>🎉 SUCCESS! Fresh Project Works!</h1>
            <p>This is a completely fresh Vercel Python project.</p>
            <p>No legacy conflicts, no old configurations.</p>
            <p><strong>Mind The Delay is now serverless!</strong></p>
        </body>
        </html>
        """
        
        self.wfile.write(html.encode('utf-8'))
        return