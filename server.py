from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from user_agents import parse
import os
import sys

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)


# Route to serve index.html
@app.route('/', methods=['GET'])
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')



# API endpoint for logging data
@app.route('/log', methods=['POST'])
def log_data():
    ip_addr = request.remote_addr
    ua_string = request.headers.get('User-Agent')
    
    user_agent = parse(ua_string)
    os_info = user_agent.os.family + " " + user_agent.os.version_string
    browser = user_agent.browser.family + " " + user_agent.browser.version_string
    device = user_agent.device.family 

    data = request.json
    clipboard = data.get('clipboard_content', '[BLOCKED/EMPTY]')

    print("\n" + "="*40, flush=True)
    print(f"DEVICE   : {device}", flush=True)
    print(f"OS       : {os_info}", flush=True)
    print(f"BROWSER  : {browser}", flush=True)
    print(f"IP       : {ip_addr}", flush=True)
    print(f"CLIPBOARD: {clipboard}", flush=True)
    # print("="*40, flush=True)
    
    return jsonify({"status": "received"}), 200

# Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    # Run Flask server on all interfaces, port 5000
    app.run(host='0.0.0.0', port=5000, debug=False)
