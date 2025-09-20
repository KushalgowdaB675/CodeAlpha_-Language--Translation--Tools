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

