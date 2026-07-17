from bot.orders import get_balance, get_positions

print("=" * 50)
print("ACCOUNT BALANCE")
print("=" * 50)

for item in get_balance():
    print(item)

print("\n")

print("=" * 50)
print("OPEN POSITIONS")
print("=" * 50)

for item in get_positions():
    print(item)