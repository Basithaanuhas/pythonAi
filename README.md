# 🤖 Basitha AI Assistant

A Python-based AI assistant with both a **command-line interface** and a modern **GUI**, supporting online (Gemini) and offline (Ollama) AI models, Wikipedia lookup, web search, math calculation, and text-to-speech.

---

## ✨ Features

| Command | Description | Example |
|---|---|---|
| `online <question>` | Ask Google Gemini AI (requires internet + API key) | `online what is gravity` |
| `offline <question>` | Ask local Ollama AI (no internet needed) | `offline who is newton` |
| `wiki <topic>` | Get a Wikipedia summary | `wiki Sri Lanka` |
| `search <query>` | Open a Google search in your browser | `search python tutorials` |
| `open <site>` | Open a website (youtube / facebook / chatgpt / google) | `open youtube` |
| `calc <expression>` | Solve a math calculation | `calc 9+8/2` |
| `eq <equation>` | Solve an algebraic equation | `eq x+6=9` |
| `exit` | Quit the application | `exit` |

---

## 🖥️ Modes

### GUI Mode (`gui2.py`)
A modern dark-themed chat interface built with **CustomTkinter**.
- Real-time internet status indicator (● Online / ● Offline)
- Typing animation for AI responses
- Sidebar with New Chat, Help, and Exit buttons
- Press **Enter** or click **Send** to submit

### CLI Mode (`main.py`)
A lightweight terminal-based interface — no GUI required.

---

## 📁 Project Structure

```
basitha-ai/
│
├── gui2.py           # GUI application (main interface)
├── main.py           # CLI application
├── ai.py             # AI logic (online Gemini + offline Ollama)
├── internet.py       # Web search & website opener
├── informations.py   # Wikipedia integration
├── maths.py          # Calculator & equation solver (SymPy)
├── connections.py    # Internet connectivity check
├── javis.py          # Text-to-speech (pyttsx3)
├── custom_output.py  # Coloured terminal output (colorama)
│
├── api.txt           # ← Paste your Gemini API key here (NOT committed)
├── requirements.txt  # Python dependencies
├── config.bat        # One-click dependency installer (Windows)
├── run_gui2.bat      # One-click GUI launcher (Windows)
├── run_main.bat      # One-click CLI launcher (Windows)
│
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites
- **Python 3.9+** — [Download here](https://www.python.org/downloads/)
- **Ollama** (for offline AI) — [Download here](https://ollama.com/download)
  - After installing Ollama, pull the model: `ollama pull gemma3:1b`
- **Gemini API Key** (for online AI) — [Get free key here](https://aistudio.google.com/apikey)

---

### Step 1 — Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/basitha-ai.git
cd basitha-ai
```

### Step 2 — Install dependencies

**Option A — Windows one-click:**
```
Double-click config.bat
```

**Option B — Manual (any OS):**
```bash
pip install -r requirements.txt
```

### Step 3 — Add your Gemini API key
Open `api.txt` and replace the placeholder with your real key:
```
YOUR_GEMINI_API_KEY_HERE
```
> ⚠️ **Never share or commit your `api.txt` file!** It is excluded by `.gitignore`.

### Step 4 — Run the app

**GUI (recommended):**
```
Double-click run_gui2.bat
```
or:
```bash
python gui2.py
```

**CLI:**
```
Double-click run_main.bat
```
or:
```bash
python main.py
```

---

## 🧰 Dependencies

| Library | Purpose |
|---|---|
| `customtkinter` | Modern GUI framework |
| `requests` | HTTP requests (Wikipedia, internet check) |
| `google-genai` | Google Gemini AI SDK |
| `ollama` | Local Ollama AI model client |
| `pyttsx3` | Offline text-to-speech |
| `sympy` | Symbolic math / equation solving |
| `colorama` | Coloured console output |

---

## 🔐 Security Notice

- `api.txt` is listed in `.gitignore` and will **not** be uploaded to GitHub.
- The `api.txt` in this repo contains only a **placeholder** — never your real key.
- If you accidentally commit your API key, [revoke it immediately](https://aistudio.google.com/apikey) and generate a new one.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
