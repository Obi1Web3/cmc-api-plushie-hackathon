import os, json, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone

API_KEY = os.getenv('CMC_API_KEY', '').strip()
STRIKE_PRICE = float(os.getenv('TARGET_BTC_STRIKE', '120000'))
BASE = 'https://pro-api.coinmarketcap.com'

def cmc_get(path, params=None):
    q = ('?' + urllib.parse.urlencode(params)) if params else ''
    req = urllib.request.Request(BASE + path + q, headers={'Accept': 'application/json', 'X-CMC_PRO_API_KEY': API_KEY})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode('utf-8'))

def evaluate_strike(price, strike=STRIKE_PRICE):
    dist = round(((strike - price) / price) * 100, 2)
    return {'spot_price_usd': round(price, 2), 'strike_usd': strike, 'distance_to_strike_pct': dist, 'threshold_triggered': price >= strike}

def build_report():
    if not API_KEY:
        raise ValueError('Set CMC_API_KEY in environment before running.')
    btc = cmc_get('/v1/cryptocurrency/quotes/latest', {'symbol': 'BTC'})
    btc_q = btc['data']['BTC'][0]['quote']['USD']
    report = {'timestamp_utc': datetime.now(timezone.utc).isoformat(), 'btc_oracle': evaluate_strike(float(btc_q['price'])), 'rwa_top5': [], 'rwa_quotes': {}}
    try:
        rwa_list = cmc_get('/v5/real-world-assets/assets/list', {'limit': 5, 'sort': 'tokenized_market_cap', 'sort_dir': 'desc'})
        report['rwa_top5'] = rwa_list.get('data', {}).get('rwa_assets', [])
        rwa_q = cmc_get('/v5/real-world-assets/quotes/latest', {'symbol': 'GOLD,NVDA'})
        report['rwa_quotes'] = rwa_q.get('data', {})
    except urllib.error.HTTPError as e:
        report['rwa_notice'] = f'RWA endpoint returned HTTP {e.code}'
    out_file = os.path.join(os.path.dirname(__file__), '..', 'docs', 'sample_output.json')
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    return report

if __name__ == '__main__':
    print(json.dumps(build_report(), indent=2))


