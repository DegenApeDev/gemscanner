import requests
import time
from datetime import datetime, timezone, timedelta
import json
from typing import Dict, List, Optional
from bs4 import BeautifulSoup

# Configuration
SCAN_INTERVAL = 30  # seconds
DEXSCREENER_API_URL = "https://api.dexscreener.com/latest/dex/search"
BSC_CHAIN = "bsc"
SOLANA_CHAIN = "solana"
SOLANA_RPC_URL = "https://api.mainnet-beta.solana.com"
MIN_LIQUIDITY = 1000  # $1,000 (reduced from $10k for BSC gems)
MAX_LIQUIDITY = 500000  # $500,000 (increased for more options)
MIN_VOLUME = 1000  # $1,000 (reduced from $50k - BSC gems rarely have high volume initially)
MIN_PRICE_CHANGE = 10  # 10% (reduced from 50% - more realistic for new launches)
MAX_AGE_HOURS = 24  # 24 hours (increased from 1h - BSC launches take time to gain traction)

# Track already seen pairs to avoid duplicates
seen_pairs = set()

def fetch_bsc_pairs() -> List[Dict]:
    """Fetch new trading pairs from BSC using DexScreener API."""
    try:
        print("\n🔍 Fetching BSC pairs from DexScreener...")
        # Get pairs from multiple sources to find more gems
        all_pairs = []
        
        # Search for PancakeSwap pairs (most active BSC DEX)
        response1 = requests.get(
            DEXSCREENER_API_URL,
            params={"q": "pancakeswap", "limit": 100},
            timeout=10
        )
        if response1.status_code == 200:
            data1 = response1.json()
            all_pairs.extend(data1.get("pairs", []))
        
        # Also search for general BSC pairs
        response2 = requests.get(
            DEXSCREENER_API_URL,
            params={"q": "bsc", "limit": 100},
            timeout=10
        )
        if response2.status_code == 200:
            data2 = response2.json()
            all_pairs.extend(data2.get("pairs", []))
        
        # Remove duplicates and filter for valid BSC pairs
        seen_addresses = set()
        valid_pairs = []
        
        for pair in all_pairs:
            pair_address = pair.get('pairAddress')
            if not pair_address or pair_address in seen_addresses:
                continue
            seen_addresses.add(pair_address)
            
            # Check if it's a BSC pair with required data
            chain_id = str(pair.get('chainId', '')).lower()
            if chain_id != 'bsc':
                continue
                
            # Check for required fields and non-zero values
            liquidity_usd = float(pair.get('liquidity', {}).get('usd', 0))
            volume_1h = float(pair.get('volume', {}).get('h1', 0))
            price_change_1h = float(pair.get('priceChange', {}).get('h1', 0))
            created_at = pair.get('pairCreatedAt')
            
            # Only include pairs with positive liquidity and volume
            if (liquidity_usd > 0 and 
                volume_1h >= 0 and  # Allow zero volume for very new pairs
                created_at):
                valid_pairs.append(pair)
        
        # Sort by creation time (newest first)
        valid_pairs.sort(key=lambda x: x.get('pairCreatedAt', 0), reverse=True)
        
        print(f"✅ Found {len(valid_pairs)} valid BSC pairs")
        if valid_pairs:
            newest = valid_pairs[0]
            created_time = newest.get('pairCreatedAt')
            if isinstance(created_time, (int, float)):
                # Convert Unix timestamp to readable format
                dt = datetime.fromtimestamp(created_time / 1000, tz=timezone.utc)
                print(f"📅 Newest pair: {newest.get('baseToken', {}).get('symbol')}/{newest.get('quoteToken', {}).get('symbol')} at {dt.strftime('%Y-%m-%d %H:%M UTC')}")
            else:
                print(f"📅 Newest pair: {newest.get('baseToken', {}).get('symbol')}/{newest.get('quoteToken', {}).get('symbol')}")
        
        return valid_pairs
        
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []

def fetch_solana_pairs() -> List[Dict]:
    """Fetch new trading pairs from Solana using DexScreener API."""
    try:
        print("\n🔍 Fetching Solana pairs from DexScreener...")
        # Get pairs from multiple sources to find more gems
        all_pairs = []
        
        # Search for Raydium pairs (most active Solana DEX)
        response1 = requests.get(
            DEXSCREENER_API_URL,
            params={"q": "raydium", "limit": 100},
            timeout=10
        )
        if response1.status_code == 200:
            data1 = response1.json()
            all_pairs.extend(data1.get("pairs", []))
        
        # Also search for general Solana pairs
        response2 = requests.get(
            DEXSCREENER_API_URL,
            params={"q": "solana", "limit": 100},
            timeout=10
        )
        if response2.status_code == 200:
            data2 = response2.json()
            all_pairs.extend(data2.get("pairs", []))
        
        # Remove duplicates and filter for valid Solana pairs
        seen_addresses = set()
        valid_pairs = []
        
        for pair in all_pairs:
            pair_address = pair.get('pairAddress')
            if not pair_address or pair_address in seen_addresses:
                continue
            seen_addresses.add(pair_address)
            
            # Check if it's a Solana pair with required data
            chain_id = str(pair.get('chainId', '')).lower()
            if chain_id != 'solana':
                continue
                
            # Check for required fields and non-zero values
            liquidity_usd = float(pair.get('liquidity', {}).get('usd', 0))
            volume_1h = float(pair.get('volume', {}).get('h1', 0))
            price_change_1h = float(pair.get('priceChange', {}).get('h1', 0))
            created_at = pair.get('pairCreatedAt')
            
            # Only include pairs with positive liquidity and volume
            if (liquidity_usd > 0 and 
                volume_1h >= 0 and  # Allow zero volume for very new pairs
                created_at):
                valid_pairs.append(pair)
        
        # Sort by creation time (newest first)
        valid_pairs.sort(key=lambda x: x.get('pairCreatedAt', 0), reverse=True)
        
        print(f"✅ Found {len(valid_pairs)} valid Solana pairs")
        if valid_pairs:
            newest = valid_pairs[0]
            created_time = newest.get('pairCreatedAt')
            if isinstance(created_time, (int, float)):
                # Convert Unix timestamp to readable format
                dt = datetime.fromtimestamp(created_time / 1000, tz=timezone.utc)
                print(f"📅 Newest pair: {newest.get('baseToken', {}).get('symbol')}/{newest.get('quoteToken', {}).get('symbol')} at {dt.strftime('%Y-%m-%d %H:%M UTC')}")
            else:
                print(f"📅 Newest pair: {newest.get('baseToken', {}).get('symbol')}/{newest.get('quoteToken', {}).get('symbol')}")
        
        return valid_pairs
        
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []

def monitor_kol_buys(kol_data: List[Dict]) -> None:
    """Monitor KOL wallets for buy transactions."""
    try:
        seen_transactions = set()  # Track seen transaction signatures
        
        print(f"👀 Monitoring {len(kol_data)} KOL wallets for buys...")
        
        for kol in kol_data[:5]:  # Monitor first 5 wallets to avoid rate limits
            wallet_address = kol['wallet']
            kol_name = kol['name']
            try:
                # Get recent transaction signatures (last 10 transactions)
                payload = {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "getSignaturesForAddress",
                    "params": [wallet_address, {"limit": 10}]
                }
                
                response = requests.post(SOLANA_RPC_URL, json=payload, timeout=10)
                if response.status_code != 200:
                    continue
                    
                signatures_data = response.json()
                if not signatures_data.get('result'):
                    continue
                    
                for sig_info in signatures_data['result']:
                    sig = sig_info['signature']
                    if sig in seen_transactions:
                        continue
                    seen_transactions.add(sig)
                    
                    # Get transaction details
                    tx_payload = {
                        "jsonrpc": "2.0",
                        "id": 1,
                        "method": "getTransaction",
                        "params": [sig, {"encoding": "jsonParsed"}]
                    }
                    
                    tx_response = requests.post(SOLANA_RPC_URL, json=tx_payload, timeout=10)
                    if tx_response.status_code != 200:
                        continue
                        
                    tx_data = tx_response.json()
                    transaction = tx_data.get('result')
                    if not transaction:
                        continue
                        
                    block_time = transaction.get('blockTime')
                    if not block_time:
                        continue
                        
                    # Check if transaction is recent (within last hour)
                    tx_time = datetime.fromtimestamp(block_time, tz=timezone.utc)
                    if datetime.now(timezone.utc) - tx_time > timedelta(hours=1):
                        continue
                    
                    # Check for buy patterns (simplified - look for token transfers)
                    meta = transaction.get('meta', {})
                    pre_balances = meta.get('preTokenBalances', [])
                    post_balances = meta.get('postTokenBalances', [])
                    
                    buys_found = []
                    for post_balance in post_balances:
                        if post_balance['owner'] == wallet_address:
                            token_address = post_balance['mint']
                            post_amount = int(post_balance['uiTokenAmount']['amount'])
                            
                            # Find corresponding pre-balance
                            pre_amount = 0
                            for pre_balance in pre_balances:
                                if (pre_balance['owner'] == wallet_address and 
                                    pre_balance['mint'] == token_address):
                                    pre_amount = int(pre_balance['uiTokenAmount']['amount'])
                                    break
                            
                            if post_amount > pre_amount:
                                # Wallet received tokens - potential buy
                                buys_found.append({
                                    'token': token_address,
                                    'amount': post_amount - pre_amount
                                })
                    
                    if buys_found:
                        for buy in buys_found:
                            print(f"\n🛒 KOL Buy Detected!")
                            print(f"   KOL: {kol_name}")
                            print(f"   Token: {buy['token']}")
                            print(f"   Amount: {buy['amount']}")
                            print(f"   Tx: https://solscan.io/tx/{sig}")
                            print(f"   Time: {tx_time.strftime('%H:%M UTC')}")
                            
                            # Also save to file
                            try:
                                with open('kol_buys.txt', 'a') as f:
                                    f.write(f"\n{tx_time.isoformat()} - KOL Buy\n")
                                    f.write(f"KOL: {kol_name}\n")
                                    f.write(f"Wallet: {wallet_address}\n")
                                    f.write(f"Token: {buy['token']}\n")
                                    f.write(f"Amount: {buy['amount']}\n")
                                    f.write(f"Tx: https://solscan.io/tx/{sig}\n")
                                    f.write("="*50 + "\n")
                            except Exception as e:
                                print(f"⚠️ Error saving buy to file: {e}")
                                
            except Exception as e:
                print(f"⚠️ Error monitoring {kol_name}: {e}")
                continue
                
    except Exception as e:
        print(f"❌ Error in KOL monitoring: {e}")

def parse_timestamp(timestamp_input) -> datetime:
    """Parse timestamp - handles both string and Unix timestamp formats."""
    try:
        if isinstance(timestamp_input, (int, float)):
            # Handle Unix timestamp (milliseconds)
            return datetime.fromtimestamp(timestamp_input / 1000, tz=timezone.utc)
        elif isinstance(timestamp_input, str):
            # Handle ISO 8601 string timestamp
            if timestamp_input.endswith('Z'):
                timestamp_input = timestamp_input[:-1] + '+00:00'
            return datetime.fromisoformat(timestamp_input)
        else:
            # Fallback for any other type
            return datetime.now(timezone.utc)
    except (ValueError, TypeError, OSError):
        return datetime.now(timezone.utc)

def is_potential_gem(pair: Dict) -> bool:
    """Check if a pair meets the gem criteria."""
    try:
        # Get values with safe defaults
        liquidity_usd = float(pair.get('liquidity', {}).get('usd', 0))
        volume_1h = float(pair.get('volume', {}).get('h1', 0))
        price_change_1h = float(pair.get('priceChange', {}).get('h1', 0))
        created_at = pair.get('pairCreatedAt')
        
        # Basic validation - liquidity and creation time are required
        if liquidity_usd <= 0 or not created_at:
            return False

        # Check liquidity range
        if not (MIN_LIQUIDITY <= liquidity_usd <= MAX_LIQUIDITY):
            return False

        # Check volume (minimum threshold)
        if volume_1h < MIN_VOLUME:
            return False

        # Check price change (positive movement)
        if price_change_1h < MIN_PRICE_CHANGE:
            return False

        # Check pair age (not too old)
        try:
            created_dt = parse_timestamp(created_at)
            age_hours = (datetime.now(timezone.utc) - created_dt).total_seconds() / 3600
            if age_hours > MAX_AGE_HOURS:
                return False
        except (ValueError, TypeError, OSError):
            # If we can't parse the timestamp, skip this pair
            return False

        return True

    except (TypeError, ValueError, KeyError) as e:
        # Any other validation errors mean skip this pair
        return False

def get_kol_wallets() -> List[Dict]:
    """Load KOL wallet addresses from kol.json file."""
    try:
        print("🔍 Loading KOL wallets from kol.json...")
        with open('kol.json', 'r') as f:
            data = json.load(f)
        
        kols = []
        for kol in data.get('kol_wallets', []):
            wallet = kol.get('wallet')
            name = kol.get('name', 'Unknown')
            if wallet and len(wallet) > 30:  # Valid Solana address length
                kols.append({
                    'name': name,
                    'wallet': wallet,
                    'description': kol.get('description', '')
                })
        
        print(f"✅ Loaded {len(kols)} KOL wallet addresses")
        return kols
        
    except FileNotFoundError:
        print("⚠️ kol.json not found. Please create kol.json with KOL wallet addresses.")
        print("Example format:")
        print('{"kol_wallets": [{"name": "KOL Name", "wallet": "SOLANA_ADDRESS", "description": "Description"}]}')
        return []
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing kol.json: {e}")
        return []
    except Exception as e:
        print(f"❌ Error loading KOL wallets: {e}")
        return []

def format_output(pair: Dict) -> str:
    """Format the output for a potential gem."""
    base_token = pair.get('baseToken', {})
    quote_token = pair.get('quoteToken', {})
    chain_id = pair.get('chainId', 'bsc').lower()
    
    return f"""
    🚀 Potential Gem Found! 🚀
    -------------------------
    Pair: {base_token.get('symbol', '?')}/{quote_token.get('symbol', '?')}
    Name: {base_token.get('name', 'N/A')}
    Price: ${float(pair.get('priceUsd', 0)):.10f}
    Liquidity: ${float(pair.get('liquidity', {}).get('usd', 0)):,.2f}
    1h Volume: ${float(pair.get('volume', {}).get('h1', 0)):,.2f}
    1h Change: {float(pair.get('priceChange', {}).get('h1', 0)):+.2f}%
    Age: {(datetime.now(timezone.utc) - parse_timestamp(pair.get('pairCreatedAt', ''))).total_seconds() / 60:.1f} minutes
    DexScreener: https://dexscreener.com/{chain_id}/{pair.get('pairAddress', '')}
    -------------------------
    """

def scan_for_gems():
    """Main function to scan for potential gems and monitor KOL buys."""
    # Get KOL wallets once at startup
    kol_data = get_kol_wallets()
    
    print(f"🚀 Starting BSC & Solana Gem Scanner with KOL Monitoring - Checking every {SCAN_INTERVAL} seconds")
    print(f"📊 Filters:")
    print(f"   • Liquidity: ${MIN_LIQUIDITY:,.0f}-${MAX_LIQUIDITY:,.0f}")
    print(f"   • Min Volume (1h): ${MIN_VOLUME:,.0f}+")
    print(f"   • Min Price Change (1h): {MIN_PRICE_CHANGE}%+")
    print(f"   • Max Age: <{MAX_AGE_HOURS}h")
    print(f"   • KOL Wallets: {len(kol_data)}")
    print("⏳ Initial scan...")
    
    while True:
        try:
            # Fetch pairs from both chains
            bsc_pairs = fetch_bsc_pairs()
            solana_pairs = fetch_solana_pairs()
            all_pairs = bsc_pairs + solana_pairs
            
            current_time = datetime.now(timezone.utc)
            
            new_gems_found = 0
            for pair in all_pairs:
                pair_address = pair.get('pairAddress')
                if not pair_address or pair_address in seen_pairs:
                    continue
                    
                seen_pairs.add(pair_address)
                
                if is_potential_gem(pair):
                    new_gems_found += 1
                    print("\n🎯 Found potential gem!")
                    print(format_output(pair))
                    
                    # Also print to a file for persistence
                    try:
                        with open('gem_scanner_finds.txt', 'a') as f:
                            f.write(f"\n{datetime.now(timezone.utc).isoformat()} - Found gem\n")
                            f.write(format_output(pair))
                            f.write("\n" + "="*50 + "\n")
                    except Exception as e:
                        print(f"⚠️ Error saving to file: {e}")
            
            # Monitor KOL wallets for buys
            if kol_data:
                monitor_kol_buys(kol_data)
            
            if new_gems_found == 0 and all_pairs:
                print(f"🔍 Scanned {len(all_pairs)} pairs ({len(bsc_pairs)} BSC, {len(solana_pairs)} Solana), no new gems found this cycle")
            
            # Sleep before next scan
            time.sleep(SCAN_INTERVAL)
            
        except KeyboardInterrupt:
            print("\n👋 Stopping scanner...")
            break
        except Exception as e:
            print(f"⚠️ Error in main loop: {e}")
            time.sleep(10)  # Wait a bit before retrying on error

if __name__ == "__main__":
    scan_for_gems()