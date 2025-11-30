from flask import Flask, request, jsonify, send_from_directory
from .chatbot import simple_response
import logging, os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__, static_folder='static')

@app.route('/', methods=['GET'])
def index():
    return jsonify(message="Chatbot API running. Endpoints: /health, /chat"), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify(status='ok'), 200

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json(force=True, silent=True) or {}
    message = data.get('message', '')
    if not message:
        return jsonify(error='no message provided'), 400
    logger.info("Incoming message: %s", message)
    try:
        reply = simple_response(message)
    except Exception:
        logger.exception("Error while generating reply")
        return jsonify(error='internal error'), 500
    return jsonify(reply=reply), 200

# Serve favicon if present in static, otherwise return 204 to avoid 404
@app.route('/favicon.ico')
def favicon():
    static_dir = os.path.join(app.root_path, 'static')
    favicon_path = os.path.join(static_dir, 'favicon.ico')
    if os.path.exists(favicon_path):
        return send_from_directory(static_dir, 'favicon.ico')
    return ('', 204)

if __name__ == '__main__':
    debug = bool(os.getenv('FLASK_DEBUG', False))
    app.run(host='0.0.0.0', port=5000, debug=debug)
