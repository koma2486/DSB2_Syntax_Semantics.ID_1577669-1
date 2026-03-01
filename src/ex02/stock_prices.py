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
    comp = mi_input.capitalize()

    if comp in COMPANIES:
        flag = COMPANIES[comp]
        price = STOCKS[flag]
        print(price)
    else:
        print("Unknown company")    

    

if __name__ == '__main__':
    input()        
