
import pyfiglet
import sys
import random

def ascii():
    if len(sys.argv) == 1:
        font = random.choice(pyfiglet.FigletFont.getFonts())

    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        font = sys.argv[2]

        if font not in pyfiglet.FigletFont.getFonts():
            sys.exit("Invalid usage")

    else:
        sys.exit("Invalid usage")

    text = input("Input: ")
    print(f"Output:\n{pyfiglet.figlet_format(text, font=font)}")


def main():
    ascii()


main()
