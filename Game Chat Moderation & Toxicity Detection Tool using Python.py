import tkinter as tk
from tkinter import messagebox, filedialog

# ---------- BANNED WORDS (Gaming Context) ----------
banned_words = ["hack", "cheat", "abuse", "toxic", "noob", "lag"]

analysis_result = ""

# ---------- FUNCTIONS ----------
def get_chat():
    return chat_box.get("1.0", tk.END).strip()

def analyze_chat():
    global analysis_result
    text = get_chat()

    if text == "":
        messagebox.showwarning("Warning", "Chat message is empty")
        return

    # Character and word count
    char_count = len(text)
    word_count = len(text.split())

    # Vowel count (Pythonic way)
    vowel_count = sum(1 for ch in text if ch in "aeiouAEIOU")

    # Banned words detection
    found_words = []
    for word in banned_words:
        if word in text.lower():
            found_words.append(word)

    # Spam detection
    spam_status = "YES (Spam)" if char_count > 120 else "NO"

    # Final moderation report
    analysis_result = (
        "GAME CHAT MODERATION REPORT\n"
        "-----------------------------\n"
        f"Characters       : {char_count}\n"
        f"Words            : {word_count}\n"
        f"Vowels           : {vowel_count}\n"
        f"Spam Detected    : {spam_status}\n"
        f"Banned Words     : {', '.join(found_words) if found_words else 'None'}"
    )

    result_label.config(text=analysis_result)

def save_report():
    if analysis_result == "":
        messagebox.showwarning("Warning", "No report to save")
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "w") as f:
            f.write(analysis_result)
        messagebox.showinfo("Success", "Moderation report saved successfully!")

def clear_chat():
    chat_box.delete("1.0", tk.END)
    result_label.config(text="")

# ---------- GUI ----------
window = tk.Tk()
window.title("Game Chat Moderation System")
window.geometry("560x620")
window.config(bg="#1e1e2f")

# Title
tk.Label(
    window,
    text="🎮 Game Chat Moderation Tool",
    font=("Arial", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
).pack(pady=10)

# Chat Input
tk.Label(window, text="Player Chat Message:", bg="#1e1e2f", fg="white").pack()
chat_box = tk.Text(window, height=7, width=60)
chat_box.pack(pady=10)

# Buttons
btn_frame = tk.Frame(window, bg="#1e1e2f")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Analyze Chat", width=20, command=analyze_chat).grid(row=0, column=0, pady=5)
tk.Button(btn_frame, text="Clear Chat", width=20, command=clear_chat).grid(row=1, column=0, pady=5)
tk.Button(btn_frame, text="Save Report", width=20, command=save_report).grid(row=2, column=0, pady=5)

# Result Display
result_label = tk.Label(
    window,
    text="",
    bg="#1e1e2f",
    fg="#00ffcc",
    font=("Arial", 11),
    wraplength=500,
    justify="left"
)
result_label.pack(pady=15)

# Exit Button
tk.Button(
    window,
    text="Exit",
    bg="red",
    fg="white",
    width=15,
    command=window.destroy
).pack(pady=10)

window.mainloop()
