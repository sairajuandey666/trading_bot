from bot.client import client

try:
    balance = client.futures_account_balance()

    print("=" * 50)
    print("✅ Connected Successfully!")
    print("=" * 50)

    for item in balance:
        print(item)

except Exception as e:
    print("❌ Connection Failed")
    print(type(e).__name__)
    print(e)
    