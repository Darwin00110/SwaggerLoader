import os, sys
import keyboard
import webbrowser

args = sys.argv

def InitHook():
    webbrowser.open(args[2])

if len(args) > 2:
    print("pressione esc para fechar o programa")
    keyboard.add_hotkey(args[1], InitHook)
    keyboard.add_hotkey('esc', lambda: os._exit(0))
    keyboard.wait()
else:
    print("Url ou hotkey não informados")