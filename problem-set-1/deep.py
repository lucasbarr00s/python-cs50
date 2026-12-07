def deep(a: str):
    a = a.lower().strip()
    if (a == "42") or (a == "forty-two") or (a == "forty two"):
        return "Yes"
    else:
        return "No"
def main():
    answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
    print(deep(answer))

main()
