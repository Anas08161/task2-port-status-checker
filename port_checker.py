import socket

def check_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((host, port))
        if result == 0:
            return "Open"
        else:
            return "Closed"
    finally:
        s.close()

def parse_ports(text):
    if "-" in text:
        parts = text.split("-", 1)
        start = int(parts[0])
        end = int(parts[1])
        if start < 1 or end > 65535 or end < start:
            raise ValueError("Enter a valid port range")
        if end - start + 1 > 100:
            raise ValueError("Range too big, maximum 100 ports")
        return list(range(start, end + 1))
    port = int(text)
    if port < 1 or port > 65535:
        raise ValueError("Enter a port between 1 and 65535")
    return [port]

def get_input(prompt, default):
    try:
        value = input(prompt).strip()
        return value if value else default
    except EOFError:
        return default

def main():
    print("Port Status Checker")
    print("Permission note: Only check systems you own or may test, like 127.0.0.1 or scanme.nmap.org")
    host = get_input("Enter host (127.0.0.1 or scanme.nmap.org): ", "127.0.0.1")

    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Error: Host name '{host}' cannot be resolved. Check spelling and try again.")
        return

    port_text = get_input("Enter a port (8000) or range (20-25): ", "8000")

    try:
        ports = parse_ports(port_text)
    except ValueError as error:
        print(f"Error: {error}")
        return

    for port in ports:
        status = check_port(host, port)
        print(f"{host}:{port} is {status}")

    print("Port notes: 22 is SSH, 80 is HTTP, 443 is HTTPS")

if __name__ == "__main__":
    main()
