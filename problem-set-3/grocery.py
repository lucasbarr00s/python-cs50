def grocery():
    fruits = {}
    t = 1
    while True:
        try:
            fruit = input().upper()

            if fruit in fruits:
                t += 1
                fruits[f"{fruit}"] = t

            if fruit not in fruits:
                fruits[f"{fruit}"] = 1
        except EOFError:
            for i in sorted(fruits):
                print(f"{fruits[i]} {i}")
            break

def main():
    grocery()
main()
