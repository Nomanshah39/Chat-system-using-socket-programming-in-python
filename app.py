from flask import Flask, render_template, request
from flask_socketio import SocketIO, send, emit, join_room, leave_room

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

users = {}  # Maps session ID to username

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print(f'Client connected: {request.sid}')

@socketio.on('disconnect')
def handle_disconnect():
    username = users.get(request.sid, "Unknown user")
    send(f"{username} has left the chat.", broadcast=True)
    users.pop(request.sid, None)
    print(f'Client disconnected: {request.sid}')

@socketio.on('join')
def handle_join(username):
    users[request.sid] = username
    send(f"{username} has joined the chat!", broadcast=True)

@socketio.on('message')
def handle_message(msg):
    username = users.get(request.sid, "Anonymous")
    full_message = f"{username}: {msg}"
    send(full_message, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)
