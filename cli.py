import typer
from bot.client import BinanceFuturesClient
from bot.orders import execute_order
import os
from dotenv import load_dotenv
load_dotenv()



app = typer.Typer()

# Replace these with your testnet API keys
API_KEY = os.getenv("BINANCE_API_KEY") 
API_SECRET = os.getenv("BINANCE_API_SECRET")
client = BinanceFuturesClient(API_KEY, API_SECRET, testnet=True)

@app.command()
def order(
    symbol: str = typer.Option(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT)")
):
    """
    Place a Binance Futures order on Testnet
    """
    execute_order(client, symbol, side, order_type, quantity, price)

if __name__ == "__main__":
    app()