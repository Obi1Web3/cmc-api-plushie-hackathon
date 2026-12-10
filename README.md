<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=2800&pause=700&color=39FF14&center=true&vCenter=true&width=700&lines=root%40obi1web3%3A~%24+cd+cmc-rwa-oracle-monitor;Loading+CMC+endpoints;Checking+RWA+parity;Oracle+monitor+ready." alt="CMC RWA Oracle Monitor" />

[![Repo Card](https://github-readme-stats.vercel.app/api/pin/?username=Obi1Web3&repo=cmc-rwa-oracle-monitor&theme=chartreuse-dark&hide_border=true)](https://github.com/Obi1Web3/cmc-rwa-oracle-monitor)

</div>

```console
obiwan@obi1web3:~$ git clone [https://github.com/Obi1Web3/cmc-rwa-oracle-monitor.git](https://github.com/Obi1Web3/cmc-rwa-oracle-monitor.git)
Cloning into 'cmc-rwa-oracle-monitor'...
remote: Enumerating objects: done.
Receiving objects: 100% (128/128), done.

obiwan@obi1web3:~$ cd cmc-rwa-oracle-monitor
obiwan@obi1web3:~/cmc-rwa-oracle-monitor$ python src/cmc_oracle_monitor.py
[ OK ] CMC API key loaded
[ OK ] RWA quotes fetched
[ OK ] Strike thresholds evaluated
[ OK ] Evidence written to docs/sample_output.json
```

# CMC RWA & Prediction Market Oracle Monitor (#BuildwithCMC Round 2)

Built by **Obiwan Obibo (@Obi1Web3)** for the **Build with CMC: API Hackathon (Plushie)** — **Real World Assets** Track.

## Explicitly Named CoinMarketCap API Endpoints Used

1. `GET /v5/real-world-assets/assets/list` — Tracks top tokenized Real-World Assets (Gold, Equities, Treasuries) by tokenized market cap.
2. `GET /v5/real-world-assets/quotes/latest` — Compares onchain tokenized asset quotes (PAXG, XAUt, NVDAX, NVDAon) against TradFi spot benchmarks.
3. `GET /v1/cryptocurrency/quotes/latest` — Verifies real-time BTC spot prices against deterministic binary prediction market strike thresholds ($120,000 USD).

## Overview

The CMC RWA & Prediction Market Oracle Monitor checks whether tokenized real-world assets are trading in line with their traditional finance benchmarks, and whether prediction market strike levels are consistent with live BTC spot prices.

It produces a JSON evidence file that can be reviewed manually, consumed by an agent, or used as an oracle sanity check before a prediction market settles.

## Features

- Lists top tokenized RWAs by tokenized market cap
- Compares tokenized gold and equities against TradFi spot benchmarks
- Verifies BTC spot prices against deterministic strike thresholds
- Writes reproducible JSON evidence for review
- Includes unit tests for strike logic

## Quickstart

1. Copy `.env.example` to `.env` and set `CMC_API_KEY`.
2. Run the tests:

```bash
python -m unittest discover -s tests
```

3. Generate live JSON evidence:

```bash
python src/cmc_oracle_monitor.py
```

The output is written to:

```text
docs/sample_output.json
```

## Requirements

- Python 3.10 or newer
- A CoinMarketCap API key
- Git

## Installation

```bash
git clone [https://github.com/Obi1Web3/cmc-rwa-oracle-monitor.git](https://github.com/Obi1Web3/cmc-rwa-oracle-monitor.git)
cd cmc-rwa-oracle-monitor
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Configuration

Create your local environment file:

```bash
cp .env.example .env
```

Set your key:

```text
CMC_API_KEY=your-coinmarketcap-api-key
```

Do not commit `.env` to version control.

## Usage

Run the monitor:

```bash
python src/cmc_oracle_monitor.py
```

Expected output:

```text
[ OK ] Fetched RWA asset list
[ OK ] Fetched latest RWA quotes
[ OK ] Fetched BTC spot quote
[ OK ] Strike threshold evaluation complete
[ OK ] Wrote docs/sample_output.json
```

## How It Works

1. Loads the CMC API key from `.env`.
2. Calls the RWA asset list endpoint to identify tracked tokenized assets.
3. Calls the latest RWA quotes endpoint to retrieve onchain prices.
4. Compares those quotes with TradFi spot benchmarks.
5. Calls the cryptocurrency quotes endpoint to verify BTC against strike thresholds.
6. Writes a structured JSON evidence file.

## Testing

```bash
python -m unittest discover -s tests
```

## Developer API Feedback

Splitting static metadata from live tokenized RWA quotes (`/v5/real-world-assets/quotes/latest`) makes building parity monitors straightforward. However, intraday RWA intervals (5m–45m) and `/v5/real-world-assets/market-pairs/list` are gated to Growth/Enterprise tiers, limiting granular DEX liquidity checks on Startup keys.

## Roadmap

- Add historical RWA parity charts
- Add configurable strike threshold sets
- Add multi-asset prediction market checks
- Add JSON schema validation for evidence output

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a pull request with a clear description.

## License

MIT License.
