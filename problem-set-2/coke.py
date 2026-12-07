def coke(amount):
    x = True
    while True:
        if amount != 0 and amount > 0:
            print(f"Amount Due: {amount}")
            value = int(input("Insert Coin: "))
            if (value == 25 or value == 10 or value == 5):
                amount -= value
        else:
            print(f"Change Owed: {abs(amount)}")
            break

def main():
    amount = 50
    coke(amount)

main()
