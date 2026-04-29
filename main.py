import requests

API_KEY ="39HN72S9MAHQX4YE"

def get_stock_quote(ticker):
    url = f"https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": ticker.upper(),
        "apikey": API_KEY
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        if "Global Quote" not in data or not data["Global Quote"]:
            print(f"Could not find data for '{ticker}'. Check the ticker symbol.")
            return

        quote = data["Global Quote"]

        print("\n" + "=" * 40)
        print(f"  Stock: {quote['01. symbol']}")
        print(f"  Price: ${float(quote['05. price']):.2f}")
        print(f"  Change: {quote['09. change']} ({quote['10. change percent']})")
        print(f"  Volume: {int(quote['06. volume']):,}")
        print("=" * 40 + "\n")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    ticker = input("Enter stock ticker symbol (e.g. AAPL): ")
    get_stock_quote(ticker)