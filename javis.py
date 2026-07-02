import pyttsx3

def speek(text):
    try:
        engine = pyttsx3.init()

        engine.setProperty('rate', 170)
        engine.say(text)
        engine.runAndWait()
    except:
        pass
    