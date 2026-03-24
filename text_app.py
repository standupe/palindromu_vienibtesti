import tkinter as tk
from text_logic import count_vowels, count_consonants, is_palindrome


def analyze_text():
    text = entry.get()

    try:
        vowels = count_vowels(text)
        consonants = count_consonants(text)
        palindrome = is_palindrome(text)

        result = f"Patskaņi: {vowels}\nLīdzskaņi: {consonants}\n"
        result += "Palindroms: Jā" if palindrome else "Palindroms: Nē"

        output_label.config(text=result)

    except Exception as e:
        output_label.config(text=f"Kļūda: {e}")


root = tk.Tk()
root.title("Teksta analīze")

tk.Label(root, text="Ievadi tekstu:").pack()

entry = tk.Entry(root, width=40)
entry.pack()

tk.Button(root, text="Analizēt", command=analyze_text).pack()

output_label = tk.Label(root, text="")
output_label.pack()

root.mainloop()