import tkinter as tk
from tkinter import messagebox

def decrypt_char(c, key):
    if c.isupper():
        return chr((ord(c) - ord('A') - key) % 26 + ord('A'))
    elif c.islower():
        return chr((ord(c) - ord('a') - key) % 26 + ord('a'))
    elif c.isdigit():
        return chr((ord(c) - ord('0') - key) % 10 + ord('0'))
    else:
        return c

def decrypt_text():
    text = text_input.get("1.0", tk.END).strip()
    key_input = key_entry.get()

    if not key_input.isdigit():
        messagebox.showerror("Invalid Key", "Key must be a positive integer.")
        return

    key = int(key_input)
    decrypted = ''.join(decrypt_char(c, key) for c in text)
    messagebox.showinfo("Decrypted Text", decrypted)

# GUI Setup
root = tk.Tk()
root.title("Modified Caesar Cipher Decryption")

# Text input
tk.Label(root, text="Enter Encrypted Text:").pack()
text_input = tk.Text(root, height=6, width=50)
text_input.pack()

# Key input
tk.Label(root, text="Enter Key:").pack()
key_entry = tk.Entry(root)
key_entry.pack()

# Button
tk.Button(root, text="Decrypt", command=decrypt_text).pack()

root.mainloop()
