def twttr():
    message = input("Input: ")
    output = ''
    for v in message:
        if (v != 'a' and v != 'A') and (v != 'e' and v != 'E') and (v != 'i' and v != 'I') and (v != 'o' and v != 'O') and (v != 'u' and v != 'U'):
            output += v

    return output
def main():
    result = twttr()

    print(f"Output: {result}")

main()
