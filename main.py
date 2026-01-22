#!/usr/bin/env python3
"""
PORT HUNTER V1.0 - Multi-threaded Network Port Scanner
A fast port scanner that checks for open ports on target IP addresses or domains.
"""

import socket
import threading
import sys
from queue import Queue
from datetime import datetime
import colorama
from colorama import Fore, Style

# Initialize colorama for colored output
colorama.init(autoreset=True)

# Configuration
target = ""
queue = Queue()
open_ports = []

def port_scan(port):
    """
    Attempts to connect to a specific port on the target IP.
    If connection is successful, the port is considered OPEN.
    """
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1) # Wait max 1 second for response
        
        # Try to connect
        result = s.connect_ex((target, port))
        
        if result == 0:
            open_ports.append(port)
            print(f"{Fore.GREEN}[+] Port {port} is OPEN{Style.RESET_ALL}")
        s.close()
    except:
        pass

def worker():
    """
    Thread worker function. Gets ports from the queue and scans them.
    """
    while not queue.empty():
        port = queue.get()
        port_scan(port)
        queue.task_done()

def main():
    global target
    print(f"{Fore.CYAN}--- PORT HUNTER V1.0 (MULTI-THREADED SCANNER) ---{Style.RESET_ALL}")
    
    # 1. Get Target
    target_input = input("Enter target IP address or domain (e.g. google.com): ").strip()
    
    # Resolve domain to IP
    try:
        target = socket.gethostbyname(target_input)
        print(f"\n{Fore.YELLOW}[*] Target resolved: {target_input} -> {target}{Style.RESET_ALL}")
    except socket.gaierror:
        print(f"{Fore.RED}[!] Hostname could not be resolved.{Style.RESET_ALL}")
        sys.exit()

    print(f"{Fore.YELLOW}[*] Scanning ports 1-1024 with 100 threads...{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[*] Started at: {datetime.now()}{Style.RESET_ALL}")
    print("-" * 50)

    # 2. Fill the Queue with ports (1 to 1024)
    # Note: Scanning all 65535 ports takes longer, sticking to common ports for V1.
    for port in range(1, 1025):
        queue.put(port)

    # 3. Create Threads (The Army of Clones)
    thread_list = []
    for t in range(100):
        thread = threading.Thread(target=worker)
        thread_list.append(thread)
        
    # 4. Start Threads
    for thread in thread_list:
        thread.start()
        
    # 5. Wait for all threads to finish
    for thread in thread_list:
        thread.join()

    print("-" * 50)
    print(f"{Fore.CYAN}[*] Scan completed!{Style.RESET_ALL}")
    
    if open_ports:
        print(f"\n{Fore.GREEN}Found {len(open_ports)} open ports on {target}:{Style.RESET_ALL}")
        for p in sorted(open_ports):
            print(f"  -> Port {p}: OPEN")
    else:
        print(f"{Fore.RED}No open ports found in standard range.{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Exiting Program...{Style.RESET_ALL}")
        sys.exit()