# 🚀 Gem Scanner - BSC & Solana DEX Gem Hunter with KOL Monitoring

![Gem Scanner](https://img.shields.io/badge/Gem%20Scanner-v1.0.0-blue?style=for-the-badge&logo=ethereum&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-yellow?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**The ultimate crypto gem finder!** Scan BSC and Solana DEX pairs for potential moonshots while monitoring top KOL wallets for buy signals. Never miss the next 100x gem again! 🌕

## 🔥 Features

### 💎 Gem Detection
- **Multi-chain scanning**: BSC (PancakeSwap) + Solana (Raydium) support
- **Smart filters**: Liquidity, volume, price change, and age-based filtering
- **Real-time alerts**: Instant notifications for potential gems
- **DexScreener integration**: Direct links to trading pairs

### 👀 KOL Monitoring
- **Top trader tracking**: Monitor 50+ KOL wallets from KolScan leaderboard
- **Buy signal alerts**: Detect when influencers purchase tokens
- **Solana RPC integration**: Real-time transaction monitoring
- **Customizable KOL list**: JSON-based configuration for your favorite traders

### 📊 Analytics & Persistence
- **File logging**: All finds saved to timestamped files
- **Duplicate prevention**: Smart tracking to avoid spam
- **Performance metrics**: Scan statistics and timing
- **Export ready**: Easy data export for analysis

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Quick Start
```bash
# Clone the repository
git clone https://github.com/DegenApeDev/gemscanner.git
cd gemscanner

# Install dependencies
pip install requests beautifulsoup4

# Run the scanner
python gemscanner.py
```

### Manual Dependencies
```bash
pip install requests beautifulsoup4
```

## 🚀 Usage

### Basic Usage
```bash
python gemscanner.py
```

The scanner will:
1. Load your KOL list from `kol.json`
2. Start scanning BSC and Solana pairs every 30 seconds
3. Monitor KOL wallets for buy transactions
4. Alert you to potential gems and KOL buys
5. Save all finds to log files

### Command Line Options
- **Ctrl+C**: Gracefully stop the scanner
- **Edit kol.json**: Customize your KOL monitoring list
- **Check logs**: View `gem_scanner_finds.txt` and `kol_buys.txt`

## ⚙️ Configuration

### KOL Monitoring (`kol.json`)
Add your favorite traders to monitor:

```json
{
  "kol_wallets": [
    {
      "name": "TopTrader",
      "wallet": "SOLANA_WALLET_ADDRESS_HERE",
      "description": "Legendary memecoin sniper"
    }
  ]
}
```

### Scanner Filters
Edit these values in `gemscanner.py`:

```python
MIN_LIQUIDITY = 1000        # Minimum $1,000 liquidity
MAX_LIQUIDITY = 500000      # Maximum $500,000 liquidity
MIN_VOLUME = 1000           # Minimum $1,000 hourly volume
MIN_PRICE_CHANGE = 10       # Minimum 10% price increase
MAX_AGE_HOURS = 24          # Maximum 24 hours old
SCAN_INTERVAL = 30          # Scan every 30 seconds
```

### RPC Configuration
```python
SOLANA_RPC_URL = "https://api.mainnet-beta.solana.com"  # Solana RPC endpoint
DEXSCREENER_API_URL = "https://api.dexscreener.com/latest/dex/search"
```

## 📁 Output Files

### `gem_scanner_finds.txt`
```
2025-12-10T17:33:00 - Found gem

🚀 Potential Gem Found! 🚀
-------------------------
Pair: MOON/SOL
Name: Moon Token
Price: $0.00001234
Liquidity: $15,420.69
1h Volume: $8,765.43
1h Change: +156.78%
Age: 45.2 minutes
DexScreener: https://dexscreener.com/solana/ABC123...
-------------------------
```

### `kol_buys.txt`
```
2025-12-10T17:35:00 - KOL Buy
KOL: TopTrader
Wallet: ABC123...
Token: MOON_TOKEN_ADDRESS
Amount: 1000000
Tx: https://solscan.io/tx/TX_SIGNATURE
==================================================
```

## 🎯 Examples

### Running the Scanner
```bash
$ python gemscanner.py
🔍 Loading KOL wallets from kol.json...
✅ Loaded 12 KOL wallet addresses
🚀 Starting BSC & Solana Gem Scanner with KOL Monitoring

🔍 Fetching BSC pairs from DexScreener...
✅ Found 44 valid BSC pairs

🔍 Fetching Solana pairs from DexScreener...
✅ Found 31 valid Solana pairs

🎯 Found potential gem!
🚀 Potential Gem Found! 🚀
Pair: GEM/SOL
Price: $0.00004567
Liquidity: $25,000
1h Change: +89.12%

🛒 KOL Buy Detected!
KOL: MoonHunter
Token: GEM_TOKEN_ADDRESS
Amount: 500000
```

### Adding New KOLs
1. Open `kol.json`
2. Add new KOL entry:
```json
{
  "name": "NewTrader",
  "wallet": "SOLANA_ADDRESS_HERE",
  "description": "Rising star trader"
}
```
3. Restart the scanner

## 📋 Requirements

### Python Packages
- `requests` - HTTP client for API calls
- `beautifulsoup4` - HTML parsing (if web scraping needed)

### System Requirements
- Internet connection for DEX API access
- ~50MB RAM usage
- Minimal CPU usage

### API Access
- **DexScreener API**: Public access (no API key required)
- **Solana RPC**: Public endpoints supported
- **KolScan**: Optional web scraping (manual JSON alternative provided)

## 🤝 Contributing

We love contributions! Here's how to get involved:

### Development Setup
```bash
git clone https://github.com/DegenApeDev/gemscanner.git
cd gemscanner
pip install requests beautifulsoup4
```

### Adding Features
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Bug Reports & Feature Requests
- Use GitHub Issues
- Provide detailed descriptions
- Include error logs when possible

### Code Style
- Follow PEP 8 Python style guide
- Add docstrings to new functions
- Test your changes before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Disclaimer**: This tool is for educational and informational purposes only. Always DYOR (Do Your Own Research) before investing in cryptocurrencies. Past performance does not guarantee future results.

## 🙏 Acknowledgments

- **DexScreener** - Amazing DEX data API
- **KolScan** - KOL trading insights
- **Solana Labs** - Lightning-fast blockchain
- **PancakeSwap** - BSC DEX excellence

## 🚨 Important Notes

### Risk Warning
- **Not financial advice**: This tool helps identify opportunities but doesn't guarantee profits
- **Market volatility**: Crypto markets are highly volatile and risky
- **API limitations**: Free APIs may have rate limits
- **False positives**: Not all "gems" will moon 🚀

### Performance Tips
- **KOL monitoring**: Limits to top 5 wallets per scan to avoid rate limits
- **Scan frequency**: 30-second intervals balance speed vs. API limits
- **File logging**: Automatic cleanup of old logs recommended

### Support
- **Issues**: GitHub Issues for bug reports
- **Discussions**: GitHub Discussions for questions
- **Discord**: Join our community (coming soon!)

---

**Happy hunting! Remember: In crypto, timing is everything. This scanner gives you the edge. 🌟**
