from collections import Counter
from scapy.all import IP, TCP, UDP, ICMP, sniff

def capture():
    interface = input("Interface (ex. eth01): ").strip()
    count = int(input("How many packets? "))
    if not interface or count < 1:
        raise ValueError("enter an interface and a number of 1 or more")

    print("Capturing(30 seconds at most)...")
    try:
        packets = sniff(iface=interface, count=count, timeout=30) # captures packets with a timeout of 30 seconds
    except PermissionError:
        raise PermissionError("Run: sudo python3 toolkit.py")
    protocols = Counter() # totals per protocol
    sources = Counter() # totals per source
    for packet in packets:
        if packet.haslayer(TCP):
            protocols["TCP"] += 1
        elif packet.haslayer(UDP):
            protocols["UDP"] += 1
        elif packet.haslayer(ICMP):
            protocols["ICMP"] += 1
        else:
            protocols["Other"] += 1
        if packet.haslayer(IP): # checks for IPv4 layer
            sources[packet[IP].src] += 1 #adds to the count if yes
    print(f"Captured {len(packets)} packet(s)")
    for name, total in protocols.items():
        print(f"    {name}: {total}")
    print("Top Source IPs: ")
    for ip, total in sources.most_common(5):
        print(f"    {ip}: {total}")