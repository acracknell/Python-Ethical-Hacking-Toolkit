from Tools import crypto, monitoring, recon

TOOLS = {
    "1": ("Recon: Port Scanner", recon.port_scan),
    "2": ("Recon: Nmap Service Detection", recon.nmap_scan),
    "3": ("Crypto: Encrypt File", crypto.encrypt_file),
    "4": ("Crypto: Decrypt File", crypto.decrypt_file),
    "5": ("Crypto: Hash File", crypto.hash_file),
    "6": ("Monitoring: Packet Capture and Analysis", monitoring.capture)
}

while True:
    print("\n=== Ethical Hacking Toolkit ===")
    for number, (name, function) in TOOLS.items():
        print(f"{number}. {name}") # Goes through each menu option and prints them
    print("0. Exit")
    choice = input("Choose: ")

    if choice == "0":
        print("Exiting...")
        break
    if choice not in TOOLS:
        print("Invalid Option. Choose a number from 0-6")
        continue

    try:
        TOOLS[choice][1]() # calls chosen function
    except Exception as error:
        print(f"Error: {error}") # catch and print any errors
