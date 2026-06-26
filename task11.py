clients = ["Олександр", "Яна", "Костянтин", "Іван", "Марія"]
yay = sorted(clients, key=lambda x: len(x))
print(*yay)