# PASSWORD GENERATOR v1 - Το λειτουργικό
# Φτιάχνει τυχαίο password και το κρυπτογραφεί / αποκρυπτογραφεί με τον αλγόριθμο του Καίσαρα
import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()"

# κάθε δυσκολία -> ποιους χαρακτήρες χρησιμοποιεί
levels = {"Low": lower, "Medium": lower + upper, "Strong": lower + upper + digits + symbols}

ALPHABET = levels["Strong"]   # το "αλφάβητο" του Καίσαρα: ΟΛΟΙ οι χαρακτήρες
KEY = 3                       # πόσες θέσεις μετακινείται κάθε χαρακτήρας


def generate():
    chars = levels[seg.get()]
    password = ""
    for i in range(int(sl_len.get())):
        password =password + random.choice(chars)
        print(password)
    ent_pass.delete(0, "end")
    ent_pass.insert(0, password)
def show_length(value):
    # ο slider στέλνει την τιμή του (float, π.χ. 12.0) -> τη δείχνουμε ως ακέραιο
    lbl_len.configure(text=f"Μήκος: {int(value)}")
def caesar(text, shift):
    # κάθε χαρακτήρας πάει shift θέσεις μπροστά (ή πίσω, αν το shift είναι αρνητικό)
    # το % κάνει "κύκλο": μετά το τελευταίο γράμμα ξαναρχίζουμε από την αρχή
    result = ""
    for c in text:
        result += ALPHABET[(ALPHABET.index(c) + shift) % len(ALPHABET)]
    return result
def encrypt():
    ent_enc.delete(0, "end")
    ent_enc.insert(0, caesar(ent_pass.get(), KEY))
def decrypt():
    ent_pass.delete(0, "end")
    ent_pass.insert(0, caesar(ent_enc.get(), -KEY))
def copy():
    app.clipboard_clear()
    app.clipboard_append(ent_pass.get())
def clear():
    ent_pass.delete(0, "end")
    ent_enc.delete(0, "end")
app = ctk.CTk()
app.title("Password Generator v1")
app.geometry("500x330")

ctk.CTkLabel(app, text="Password Generator", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=3, pady=15)

ctk.CTkLabel(app, text="Δυσκολία:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
seg = ctk.CTkSegmentedButton(app, values=list(levels))
seg.set("Medium")
seg.grid(row=1, column=1, padx=10, pady=8, sticky="w")

lbl_len = ctk.CTkLabel(app, text="Μήκος: 8")
lbl_len.grid(row=2, column=0, padx=10, pady=8, sticky="e")
# από 6 έως 20, 14 "σκαλοπάτια" -> μόνο ακέραιες τιμές
sl_len = ctk.CTkSlider(app, from_=6, to=20, number_of_steps=14, width=200, command=show_length)
sl_len.set(8)
sl_len.grid(row=2, column=1, padx=10, pady=8)
ctk.CTkButton(app, text="Generate", width=90, command=generate).grid(row=2, column=2, padx=5)

ctk.CTkLabel(app, text="Password:").grid(row=3, column=0, padx=10, pady=8, sticky="e")
ent_pass = ctk.CTkEntry(app, width=200)
ent_pass.grid(row=3, column=1, padx=10, pady=8)
ctk.CTkButton(app, text="Copy", width=90, command=copy).grid(row=3, column=2, padx=5)

ctk.CTkLabel(app, text="Encrypted:").grid(row=4, column=0, padx=10, pady=8, sticky="e")
ent_enc = ctk.CTkEntry(app, width=200)
ent_enc.grid(row=4, column=1, padx=10, pady=8)

ctk.CTkButton(app, text="Encrypt ↓", width=90, command=encrypt).grid(row=5, column=0, pady=15)
ctk.CTkButton(app, text="Decrypt ↑", width=90, command=decrypt).grid(row=5, column=1, pady=15)
ctk.CTkButton(app, text="Clear", width=90, fg_color="gray40", command=clear).grid(row=5, column=2, pady=15)

app.mainloop()
