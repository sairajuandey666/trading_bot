from binance.client import Client

API_KEY = "Z6QmKfEUM4u3Yk5gMDToJVynHw0T7Kv0Ix38ZqOrRLIbCYIyWMVDZIJNTQarcYXt"
API_SECRET = "yJLlE0FkhdZ5rQjDcMOs6HkcOJv84xnJa0SMYPKJtM7p1C4UOvVRP1IdDshnzu3g"

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)

client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
