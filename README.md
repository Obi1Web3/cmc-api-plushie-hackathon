# CMC RWA & Prediction Market Oracle Monitor (#BuildwithCMC Round 2)

Built by **Obiwan Obibo (@Obi1Web3)** for the **Build with CMC: API Hackathon (Plushie)**  **Real World Assets** Track.

## Explicitly Named CoinMarketCap API Endpoints Used
1. GET /v5/real-world-assets/assets/list  Tracks top tokenized Real-World Assets (Gold, Equities, Treasuries) by tokenized market cap.
2. GET /v5/real-world-assets/quotes/latest  Compares onchain tokenized asset quotes (PAXG, XAUt, NVDAX, NVDAon) against TradFi spot benchmarks.
3. GET /v1/cryptocurrency/quotes/latest  Verifies real-time BTC spot prices against deterministic binary prediction market strike thresholds ($120,000 USD).

## Quickstart
1. Copy .env.example to .env and set CMC_API_KEY.
2. Run python -m unittest discover -s tests to verify strike logic.
3. Run python src/cmc_oracle_monitor.py to generate live JSON evidence in docs/sample_output.json.

## Developer API Feedback
Splitting static metadata from live tokenized RWA quotes (/v5/real-world-assets/quotes/latest) makes building parity monitors straightforward. However, intraday RWA intervals (5m-45m) and /v5/real-world-assets/market-pairs/list are gated to Growth/Enterprise tiers, limiting granular DEX liquidity checks on Startup keys.
