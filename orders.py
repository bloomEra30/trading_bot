from bot.client import BinanceFuturesClient
from bot.validators import validate_side, validate_order_type, validate_quantity, validate_price

def execute_order(client: BinanceFuturesClient, symbol, side, order_type, quantity, price=None):
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)

    response = client.place_order(symbol, side, order_type, quantity, price)

    if "error" in response:
        print(f"Order failed: {response['error']}")
    else:
        print("Order placed successfully!")
        print(f"OrderId: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Quantity: {response.get('executedQty')}")
        print(f"Average Price: {response.get('avgPrice')}")
    return response