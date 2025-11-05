import socket

PLC_IP = "192.168.10.100"
PLC_PORT = 5050

# Read 1 word (D0) - MC Protocol 3E Binary
frame = bytes.fromhex(
    "500000ffff03000e001000010400000000a80a00000100"
)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.settimeout(3)
    s.connect((PLC_IP, PLC_PORT))
    s.send(frame)
    try:
        resp = s.recv(1024)
        print("Response (hex):", resp.hex())
    except socket.timeout:
        print("⚠️ Timeout - no response from PLC")
