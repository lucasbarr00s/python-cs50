def snake_case(txt):
    message = ' '

    for t in txt:
        if t.isupper() == True:
            message += t.replace(t, f'_{t.lower()}')
        else:
            message += t


    return f'snake_case:{message}'

def main():
    text = input("camelCase: ")

    output = snake_case(text)

    print(output)

main()
