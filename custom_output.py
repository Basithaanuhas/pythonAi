try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except:
    COLOR = False

def coloured_text(text, color):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL

def Error(text, color=Fore.RED):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL

def Responce(text, color=Fore.LIGHTCYAN_EX):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL
def think(text, color=Fore.LIGHTGREEN_EX):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL
def help():
    print(Responce("SYSTEM:"))
    print(Responce(
"""
    online [prompt]    --> ask sometiong from online ai modle   -->eg: online path for programming
    offline [prompt]   --> ask somtiong from offline ai moddle -->eg: offline how is isac newton
    calc [calculation] --> solve a calculation               -->eg: calc 9+8/1-8
    eq [equation]      --> solve a equation                  -->eg: eq x+6=9
    search [content]   --> serch somthing from internet      -->eg: search apple
    wiki [content]     --> summary about somthing from wiki  -->rg: wiki srilanla

"""

    ))
