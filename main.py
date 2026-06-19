import asyncio
import aiohttp
from aiohttp_socks import ProxyConnector
from colorama import init, Fore
import os
import sys
from datetime import datetime

# Initialize colorama for Windows color support
init(autoreset=True)

BANNER = """
  ██▀███   ▒█████    ██████ ▄▄▄█████▓ ██ ▄█▀▄▄▄      ▄▄▄      
 ▓██ ▒ ██▒▒██▒  ██▒▒██    ▒ ▓  ██▒ ▓▒ ██▄█▒▒████▄   ▒████▄    
 ▓██ ░▄█ ▒▒██░  ██▒░ ▓██▄   ▒ ▓██░ ▒░▓███▄░▒██  ▀█▄ ▒██  ▀█▄  
 ▒██▀▀█▄  ▒██   ██░  ▒   ██▒░ ▓██▓ ░ ▓██ █▄░██▄▄▄▄██░██▄▄▄▄██ 
 ░██▓ ▒██▒░ ████▓▒░▒██████▒▒  ▒██▒ ░ ▒██▒ █▄▓█   ▓██▒▓█   ▓██▒
 ░ ▒▓ ░▒▓░░ ▒░▒░▒░ ▒ ▒▓▒ ▒ ░  ▒ ░░   ▒ ▒▒ ▓▒▒▒   ▓▒█░▒▒   ▓▒█░
   ░▒ ░ ▒░  ░ ▒ ▒░ ░ ░▒  ░ ░    ░    ░ ░▒ ▒░ ▒   ▒▒ ░ ▒   ▒▒ ░
   ░░   ░ ░ ░ ░ ▒  ░  ░  ░    ░      ░ ░░ ░  ░   ▒    ░   ▒   
    ░         ░ ░       ░            ░  ░      ░  ░     ░  ░
"""

def clear_console():
    # Clears the terminal screen (works on Windows and Linux/Mac)
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    try:
        term_width = os.get_terminal_size().columns
    except OSError:
        term_width = 80
    
    print("\n")
    for line in BANNER.strip('\n').split('\n'):
        print(Fore.RED + line.center(term_width))
    print("\n" + Fore.RED + "Proxy Tester by Rost1kaa".center(term_width) + "\n")

async def check_proxy(proxy, sem):
    async with sem:
        try:
            connector = ProxyConnector.from_url(proxy)
            async with aiohttp.ClientSession(connector=connector) as proxy_session:
                async with proxy_session.get('http://httpbin.org/ip', timeout=5) as response:
                    if response.status == 200:
                        print(Fore.GREEN + f"[+] Alive: {proxy}")
                        return proxy
        except Exception:
            print(Fore.LIGHTBLACK_EX + f"[-] Dead: {proxy}")
            return None

async def main():
    # Clear the old terminal history first
    clear_console()
    
    # Print the custom banner
    print_banner()
    
    # Ask the user for the file path (supports drag & drop)
    file_input = input(Fore.CYAN + "[?] Drop the proxy file here or enter its name (Default: proxies.txt): ").strip()
    
    # Clean up quotes that might be added by drag & drop in some terminals
    file_input = file_input.strip("'\"")
    
    if not file_input:
        file_input = "proxies.txt"

    # Read the file
    try:
        with open(file_input, "r", encoding="utf-8") as f:
            proxies = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(Fore.RED + f"\n[!] Error: File '{file_input}' not found!")
        return

    if not proxies:
        print(Fore.YELLOW + "[!] Proxy list is empty.")
        return

    print(Fore.CYAN + f"\n[*] Starting to test {len(proxies)} proxies...\n")

    # Test 100 proxies concurrently
    sem = asyncio.Semaphore(100)
    tasks = [check_proxy(proxy, sem) for proxy in proxies]
    results = await asyncio.gather(*tasks)
    
    working_proxies = [p for p in results if p is not None]
    
    # Create the output directory if it doesn't exist
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    
    # Format current date and time for the filename (YYYY-MM-DD_HH-MM-SS)
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_filename = os.path.join(output_dir, f"{current_time}.txt")
    
    # Save working proxies to the new file
    with open(output_filename, "w", encoding="utf-8") as f:
        for p in working_proxies:
            f.write(p + "\n")
            
    print(Fore.GREEN + f"\n[*] Testing completed! Found {len(working_proxies)} working proxies.")
    print(Fore.CYAN + f"[*] Results saved in: {output_filename}")

if __name__ == "__main__":
    # Fix for asyncio compatibility on Windows
    if sys.platform.startswith('win'):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n[!] Program stopped by the user.")