from emoji import emojize

def print_a_emoji():
    message = input("Input: ")
    print(f"Output: {emojize(message, language="alias")}")

def main():
    print_a_emoji()
main()
