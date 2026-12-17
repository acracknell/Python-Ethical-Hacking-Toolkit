import socket
import subprocess

def get_target():
    target = input("Target IP: ").strip()
    #blocks empty input, options like -x and mistyped IPs
    if not target or target.startswith("-"):
        raise ValueError("Invalid Input")
    if target.replace(".", "").isdigit() and target.count(".") != 3:
        raise ValueError("Invalid Input")
    return socket.gethostbyname(target) #fails if target is not real

def get_port():
    start = int(input("Start Port: "))
    end = int(input("End Port: "))
    if start < 1 or end > 65535 or start > end:
        raise ValueError("Ports must be 1-65535, start before end")
    return start, end

def port_scan():
    ip = get_target()
    start, end = get_port()
    print(f"Scanning {ip}...")
    count = 0
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock: 
            sock.settimeout(1) # wait at most 1 second
            if sock.connect_ex((ip, port)) == 0: # 0 means it connected
                print(f"Port {port} is open")
                count += 1
    print(f"Done. {count} open port(s).") # show total

def nmap_scan():
    ip = get_target()
    start, end = get_port()
    subprocess.run(["nmap", "-sV", "-p", f"{start}-{end}", ip], timeout=300) # detect service versions
