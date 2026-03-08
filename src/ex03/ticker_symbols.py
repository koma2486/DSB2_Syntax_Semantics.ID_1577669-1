import sys

def input():
    if len(sys.argv) != 2:
        return
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    tickers = {}
    for k, v in COMPANIES.items():
        tickers[v] = k
    target_tickers = sys.argv[1].upper()
    if target_tickers in tickers:
        company_name = tickers[target_tickers]
        price = STOCKS[target_tickers]
        print(f"{company_name} {price}")
    else:
        print("Unknown company")

if __name__ == "__main__":
    input()                
