def convert(message: str):
    message = message.replace(":)", "🙂")
    message = message.replace(":(", "🙁")

    return message

def main():
    message = input()

    result = convert(message)

    print(result)

main()
