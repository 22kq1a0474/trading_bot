import typer
from bot.orders import execute_order

app = typer.Typer()

@app.command()
def place_order(
    api_key: str = typer.Option(..., help="Binance API Key"),
    api_secret: str = typer.Option(..., help="Binance API Secret"),
    symbol: str = typer.Option(..., help="Trading symbol, e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price for LIMIT orders")
):
    try:
        order = execute_order(api_key, api_secret, symbol, side, order_type, quantity, price)
        typer.echo(f"Order placed successfully: {order}")
    except Exception as e:
        typer.echo(f"Error: {e}")

if __name__ == "__main__":
    app()

