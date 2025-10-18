from helpers.return_historical_data import return_historical_data
from helpers.relative_strength_index import return_relative_strength_index
from helpers.moving_average_convergance_divergance import return_macd

def main():
    ticker = "RELIANCE.NS"
    period = "100d"

    historical_data = return_historical_data(ticker, period)
    print(historical_data)
    rsi = return_relative_strength_index(historical_data)
    print(rsi)
    macd = return_macd(historical_data)
    print(macd)

if __name__ == "__main__":
    main()