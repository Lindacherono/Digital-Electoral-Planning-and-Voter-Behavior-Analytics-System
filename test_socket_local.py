import socket
try:
    s = socket.socket()
    s.settimeout(3)
    s.connect(('localhost', 5000))
    print('connected')
    s.close()
except Exception as e:
    print('error', repr(e))
