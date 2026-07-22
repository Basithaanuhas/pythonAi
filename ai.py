import ollama
import pyttsx3
from connections import has_internet
from custom_output import *
from javis import speek
from google import genai
az="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890+-*/,"
def offlineAI(question,hardness=1):

    if hardness==1:
        # This list stores the conversation history (Memory)
        messages = [
            {'role': 'system', 'content': 'You are a helpful assistant.always provide clear and concise answers.'}
        ]
    else:
        messages = [
            {'role': 'system', 'content': """You are a helpful and strict Ai assistant give directly what user needs. give cleaner answers """}
        ]

    # Add user message to history
    messages.append({'role': 'user', 'content': question})

    # Send to local Ollama server
    response = ollama.chat(
        model='gemma3:1b',
        messages=messages,
    )

    # Get bot reply and return it
    bot_reply = response['message']['content']
    clean = ''.join(char for char in bot_reply if char in az or char.isspace())
    speek(clean)

    # Add bot reply to history so it remembers the context
    messages.append({'role': 'assistant', 'content': bot_reply})

    return bot_reply

if __name__ == "__main__":
    offlineAI()


from internet import no_internet, has_internet
import os

def _load_api_key():
    """Read the Gemini API key from api.txt (same folder as this script)."""
    key_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api.txt")
    try:
        with open(key_file, "r") as f:
            key = f.read().strip()
        if not key or key == "PASTE_YOUR_GEMINI_API_KEY_HERE":
            raise ValueError("api.txt is empty or unchanged — please paste your real Gemini API key into it.")
        return key
    except FileNotFoundError:
        raise FileNotFoundError("api.txt not found. Create it in the same folder as ai.py and paste your Gemini API key inside.")

def online(user):
    if has_internet():
        client = genai.Client(api_key=_load_api_key())
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user
        )
        return response.text
    else:
        no_internet()
