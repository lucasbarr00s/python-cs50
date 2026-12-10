def verificador():
    cond = True
    while cond:
        try:
            fraction = input("Fraction: ").partition('/')

            x = int(fraction[0])
            y = int(fraction[2])

            z = x / y
        except ZeroDivisionError:
            fraction = input("Fraction: ").partition('/')

            x = int(fraction[0])
            y = int(fraction[2])

            z = x / y
        except ValueError:
            fraction = input("Fraction: ").partition('/')
            
            x = int(fraction[0])
            y = int(fraction[2])
        else:
            if x == 0 or x / y == 0.01:
                print("E")
            elif x / y == 0.99 or x/y == 1:
                print("F")
            elif x > y or x < 0:
                fraction = input("Fraction: ").partition('/')
                x = int(fraction[0])
                y = int(fraction[2])
            else:
                z = int(round(x/y,2) * 100)
                print(f"{z}%")
        cond = False

def main():
    verificador()
main()
