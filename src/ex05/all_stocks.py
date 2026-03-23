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
    mi_input = sys.argv[1]
    expressions = [expr.strip() for expr in mi_input.split(',')]
    if "" in expressions:
        return
    
    tickers = {v: k for k, v in COMPANIES.items()}
    comp_lower = {k.lower(): k for k in COMPANIES}
    tick_lower = {k.lower(): k for k in tickers}

    result = []
    for expr in expressions:
        low_expr = expr.lower()    

        if low_expr in tick_lower:
            tick = tick_lower[low_expr]
            company = tickers[tick]
            result.append(f"{tick} is a ticker symbol for {company}")
        
        elif low_expr in comp_lower:
            company = comp_lower[low_expr]
            tick = COMPANIES[company]
            price = STOCKS[tick]
            result.append(f"{company} stock price is {price}")
        
        else:
            result.append(f"{expr} is an unknown company or an unknown ticker symbol")

    print("\n".join(result))

if __name__ == "__main__":
    input()