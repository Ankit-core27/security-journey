import sys
import pyfiglet
import random

text = input("Input: ")
if len(sys.argv) == 1:
    fonts = pyfiglet.FigletFont.getFonts()
    font = random.choice(fonts)
    figlet = pyfiglet.Figlet(font)
    print(figlet.renderText(text))

elif len(sys.argv) == 3:
    font = sys.argv[2]
    figlet = pyfiglet.Figlet(font)
    print(figlet.renderText(text))
