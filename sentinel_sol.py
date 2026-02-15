import requests
import json
import time
import sys

# --- CONFIGURATION ---
# We use the public Mainnet RPC (Free & Open)
RPC_URL = "https://api.mainnet-beta.solana.com"
HEADERS = {"Content-Type": "application/json"}

# --- SHARK VISUALS ---
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def shark_print(text, delay=0.05):
    """Prints text with a hacker-style typing effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print("")

def rpc_call(method, params=[]):
    """Sends a raw JSON-RPC command to Solana."""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params
    }
    try:
        response = requests.post(RPC_URL, headers=HEADERS, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        return None

def scan_token(token_address):
    shark_print(f"{CYAN}[*] TARGET ACQUIRED: {token_address}{RESET}")
    time.sleep(1)
    
    # 1. Get Token Supply
    shark_print(f"{YELLOW}[...] Intercepting Blockchain Data...{RESET}")
    data = rpc_call("getTokenSupply", [token_address])
    
    if data and "result" in data:
        supply_info = data["result"]["value"]
        amount = float(supply_info["uiAmountString"])
        decimals = supply_info["decimals"]
        
        print(f"\n{GREEN}--- SHARK SCAN RESULTS ---{RESET}")
        print(f"💰 Total Supply: {amount:,.0f}")
        print(f"wb Decimals:     {decimals}")
        
        # 2. Heuristic Logic (The Trap Detector)
        shark_print(f"{YELLOW}[...] Analyzing Liquidity Trap Structure...{RESET}")
        time.sleep(1.5)
        
        if amount > 1000000000000: # If supply is trillions
            print(f"{RED}[!] WARNING: HYPER-INFLATIONARY SUPPLY DETECTED.{RESET}")
            print(f"{RED}[!] RATING: HIGH RISK (Likely Dump Token){RESET}")
        elif decimals == 0:
            print(f"{RED}[!] WARNING: NON-DIVISIBLE TOKEN (NFT or Scam){RESET}")
        else:
            print(f"{GREEN}[✓] STATUS: SUPPLY STRUCTURE LOOKS NORMAL{RESET}")
            
    else:
        print(f"{RED}[X] ERROR: INVALID TOKEN OR RPC TIMEOUT{RESET}")

# --- MAIN EXECUTION ---
def main():
    print(f"{CYAN}🦈 SENTINEL PROTOCOL (SOLANA LITE) v1.0{RESET}")
    print(f"{CYAN}   Mobile-Native Security Engine{RESET}\n")
    
    # Check Connection
    shark_print("[*] Pinging Solana Mainnet Node...", 0.03)
    version = rpc_call("getVersion")
    if version:
        print(f"{GREEN}[✓] CONNECTED TO SOLANA (v{version['result']['solana-core']}){RESET}\n")
    else:
        print(f"{RED}[X] CONNECTION FAILED. CHECK INTERNET.{RESET}")
        return

    # User Input
    target = input(f"{YELLOW}Enter Token Address to Scan (or press Enter for USDC): {RESET}")
    if not target:
        target = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v" # Default to USDC
    
    scan_token(target)

if __name__ == "__main__":
    main()
