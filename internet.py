from connections import has_internet
from javis import speek
from custom_output import *
import webbrowser

def no_internet():
    print(Error(f"Error: Internet unavailable"))
    speek(f"Internet unavailable sir. make sure you have a stable connection")

def search(content):
    if has_internet():
        query=f"https://google.com/search?q={content}"
        print(Responce(f"AI: Searching for {content}..."))
        webbrowser.open(query)
        speek(f"serching for {content}")
        
    else:
        no_internet()

def open_website(site_name):
    availale_sites=["youtube","facebook","chatgpt","google"]
    
    if site_name in availale_sites:
        if has_internet():
            url=f"https://{site_name}.com/"
            print(Responce(f"AI: Opening {site_name}..."))
            webbrowser.open(url)
            speek(f"Opening {site_name}")
        else:
            no_internet()
    else:
        print(Responce(f"AI: Sorry sir. {site_name} is not supported yet"))
        speek(f"Sorry sir. {site_name} is not supported yet")

        
    

