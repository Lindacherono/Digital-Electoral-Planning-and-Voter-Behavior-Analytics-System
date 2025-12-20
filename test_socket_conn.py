import socket
try:
    s = socket.socket()
    s.settimeout(3)
    s.connect(('127.0.0.1', 5000))
    print('connected')
    s.close()
except Exception as e:
    print('error', repr(e))
