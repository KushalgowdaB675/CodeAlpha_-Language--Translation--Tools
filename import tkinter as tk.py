import tkinter as tk
from tkinter import ttk, messagebox
import pyperclip
import pyttsx3
from googletrans import Translator

# Initialize translator and TTS engine
translator = Translator()
tts_engine = pyttsx3.init()

# Function to perform translation
def translate_text():
    input_text = text_input.get("1.0", tk.END).strip()
    src_lang = source_lang.get()
    tgt_lang = target_lang.get()

    if not input_text:
        messagebox.showwarning("Input Error", "Please enter text to translate.")
        return

    try:
        translated = translator.translate(input_text, src=src_lang, dest=tgt_lang)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated.text)
    except Exception as e:
        messagebox.showerror("Translation Error", str(e))

# Function to copy translated text
def copy_text():
    translated = output_text.get("1.0", tk.END).strip()
    if translated:
        pyperclip.copy(translated)
        messagebox.showinfo("Copied", "Translated text copied to clipboard.")
    else:
        messagebox.showwarning("Empty", "No translated text to copy.")

# Function for text-to-speech
def speak_text():
    translated = output_text.get("1.0", tk.END).strip()
    if translated:
        tts_engine.say(translated)
        tts_engine.runAndWait()
    else:
        messagebox.showwarning("Empty", "No translated text to speak.")

# Main window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x400")
root.resizable(False, False)

# Language options
languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-cn",
    "Japanese": "ja"
}

# Input Section
tk.Label(root, text="Enter Text:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
text_input = tk.Text(root, height=5, width=70)
text_input.pack(padx=10)

# Language Selection
frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Source Language:").grid(row=0, column=0, padx=5)
source_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly", width=15)
source_lang.set("English")
source_lang.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Target Language:").grid(row=0, column=2, padx=5)
target_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly", width=15)
target_lang.set("Hindi")
target_lang.grid(row=0, column=3, padx=5)

# Translate Button
tk.Button(root, text="Translate", command=translate_text, bg="blue", fg="white", font=("Arial", 10, "bold")).pack(pady=5)

# Output Section
tk.Label(root, text="Translated Text:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
output_text = tk.Text(root, height=5, width=70)
output_text.pack(padx=10)

# Extra Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Copy", command=copy_text, bg="green", fg="white").grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Speak", command=speak_text, bg="purple", fg="white").grid(row=0, column=1, padx=10)

# Run the application
root.mainloop()
