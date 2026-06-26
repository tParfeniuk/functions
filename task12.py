TAX_RATE = 0.20

def apply_tax(price):
    return price + price * TAX_RATE

prices = []
print("=== Касовий Апарат ===")
print("Введіть ціни товарів. Щоб завершити чек, введіть 0.")

while True:
    user_input = int(input("Ціна: "))
    if user_input == 0:
        break
    prices.append(user_input)

print(f"\nСирі дані з каси: {' '.join(map(str,prices))}")
prices_with_tax = list(map(lambda x: apply_tax(x), prices))

final_prices = list(filter(lambda x: x>100, prices_with_tax))

total_amount = sum(final_prices)

print(f"Фінальні ціни у чеку: {' '.join(map(str,final_prices))}")
print(f"До сплати: {total_amount}")