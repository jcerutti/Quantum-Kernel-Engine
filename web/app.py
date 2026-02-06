from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

def web_callback(event):
    socketio.emit("kernel_event", event)

@app.route("/")
def index():
    return render_template("index.html")

def start_web(emitter):
    emitter.subscribe(web_callback)
    socketio.run(app, port=5000)
