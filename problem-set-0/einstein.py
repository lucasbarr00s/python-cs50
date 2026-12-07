def emc(m: int, c: int):
    return m * pow(c, 2)

def main():
    mass = int(input("m: "))
    c = 300000000

    print(f"E: {emc(mass, c)}")

main()
