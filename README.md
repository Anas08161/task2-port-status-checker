# Port Status Checker

## What it does
Checks whether a TCP port on a host is Open or Closed.
Uses socket module, 1 second timeout, and connect_ex(host, port).
User can enter one port or a small range like 20-25, maximum 100 ports.

## Permission note
Only check your own computer (127.0.0.1) or scanme.nmap.org.
Never scan systems you do not own or have permission to test.
The tool may only be used on systems you own or may test.

## How to run
python port_checker.py

Enter host: 127.0.0.1
Enter a port or range: 8000

## Sample output 1: Local server running
First start server in another terminal: python -m http.server 8000
Then run this script and enter 127.0.0.1 and 8000.

127.0.0.1:8000 is Open

## Sample output 2: Local server stopped
Stop the server, then run this script again with 127.0.0.1 and 8000.

127.0.0.1:8000 is Closed

## Sample output 3: Wrong host name
Enter host: wronghost12345.invalid
Enter a port: 80

Error: Host name 'wronghost12345.invalid' cannot be resolved. Check spelling and try again.

## Sample output 4: Port range
Enter host: 127.0.0.1
Enter a port or range: 20-25

127.0.0.1:20 is Closed
127.0.0.1:21 is Closed
127.0.0.1:22 is Closed
127.0.0.1:23 is Closed
127.0.0.1:24 is Closed
127.0.0.1:25 is Closed

## Port notes
22: SSH, used for secure remote login
80: HTTP, used for normal websites
443: HTTPS, used for secure websites
