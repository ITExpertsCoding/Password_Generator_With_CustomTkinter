# PASSWORD GENERATOR v3 - Έξτρα λειτουργίες (πάνω στο v2)
# Νέα: checkbox που αφαιρεί τους "μπερδεμένους" χαρακτήρες, switch που κρύβει το password,
#      progress bar με τη "δύναμη" του password, Enter για Generate,
#      ιστορικό των 5 τελευταίων passwords
import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()"

levels = {"Low": lower, "Medium": lower + upper, "Strong": lower + upper + digits + symbols}

ALPHABET = levels["Strong"]
KEY = 3

# Δύναμη = πόσους χαρακτήρες έχω να διαλέξω × πόσους χαρακτήρες έχει το password
# Η μέγιστη δυνατή: Strong (72 χαρακτήρες) με μήκος 20 = 1440
MAX_SCORE = len(ALPHABET) * 20

# 4 κατηγορίες: θέση 0 = η χειρότερη, θέση 3 = η καλύτερη
names = ["Πολύ αδύναμο", "Αδύναμο", "Καλό", "Πολύ δυνατό"]
colors = ["red", "orange", "yellowgreen", "green"]


def theme():
    ctk.set_appearance_mode(sw.get())


def show():
    # το switch δίνει "" (φαίνεται) ή "•" (κρυφό) -> κατευθείαν στο show
    ent_pass.configure(show=sw_show.get())


def generate():
    chars = levels[seg.get()]
    # το checkbox δίνει "l1IO0" ή "" -> με "" το for δεν τρέχει καμία φορά
    for c in chk.get():
        chars = chars.replace(c, "")
    length = int(sl_len.get())
    password = ""
    for i in range(length):
        password += random.choice(chars)
    ent_pass.delete(0, "end")
    ent_pass.insert(0, password)
    # 1. Βαθμός από 0 έως 1: διαιρούμε με το μέγιστο (0 = άδεια μπάρα, 1 = γεμάτη)
    score = len(chars) * length / MAX_SCORE
    bar.set(score)
    # 2. Κατηγορία: 0..1 επί 3 = 0..3, στρογγυλεμένο = η θέση στις λίστες
    level = round(score * 3)
    bar.configure(progress_color=colors[level])
    # 3. Πόσα δευτερόλεπτα θέλει ένας υπολογιστής που δοκιμάζει
    #    1 δισεκατομμύριο (1e9) passwords το δευτερόλεπτο για να τα δοκιμάσει ΟΛΑ
    seconds = len(chars) ** length / 1e9
    lbl_info.configure(text=f"{names[level]} · σπάσιμο σε {seconds:.2g} δευτ.", text_color=colors[level])
    lines = f"{password}\n{lbl_hist.cget('text')}".split("\n")
    lbl_hist.configure(text="\n".join(lines[:5]))


def show_length(value):
    lbl_len.configure(text=f"Μήκος: {int(value)}")


def caesar(text, shift):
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
    btn_copy.configure(text="✓ Copied")
    btn_copy.after(1000, lambda: btn_copy.configure(text="📋 Copy"))


def clear():
    ent_pass.delete(0, "end")
    ent_enc.delete(0, "end")


app = ctk.CTk()
app.title("Password Generator v3")
app.geometry("480x800")
app.grid_columnconfigure((0, 1), weight=1, uniform="col")   # 2 ίσες στήλες, όλα στο κέντρο

sw = ctk.CTkSwitch(app, text="☀️ Light", onvalue="light", offvalue="dark", command=theme)
sw.grid(row=0, column=1, padx=15, pady=10, sticky="e")

ctk.CTkLabel(app, text="🔐 Password Generator", font=("Arial", 26, "bold")).grid(row=1, column=0, columnspan=2)
ctk.CTkLabel(app, text=f"Κρυπτογράφηση Καίσαρα · κλειδί {KEY}", text_color="gray").grid(row=2, column=0, columnspan=2, pady=(0, 15))

seg = ctk.CTkSegmentedButton(app, values=list(levels),
                             width=260, height=34, font=("Arial", 14))
seg.set("Medium")
seg.grid(row=3, column=0, columnspan=2, pady=5)

lbl_len = ctk.CTkLabel(app, text="Μήκος: 8", font=("Arial", 15))
lbl_len.grid(row=4, column=0, padx=10, pady=8, sticky="e")
sl_len = ctk.CTkSlider(app, from_=6, to=20, number_of_steps=14, width=170, command=show_length)
sl_len.set(8)
sl_len.grid(row=4, column=1, padx=10, pady=8, sticky="w")

btn_gen = ctk.CTkButton(app, text="🎲 Generate", command=generate, width=320, height=40,
                        corner_radius=20, font=("Arial", 16, "bold"))
btn_gen.grid(row=5, column=0, columnspan=2, pady=8)
app.bind("<Return>", lambda event: btn_gen.invoke())

chk = ctk.CTkCheckBox(app, text="Χωρίς l 1 I O 0", onvalue="l1IO0", offvalue="")
chk.grid(row=6, column=0, padx=10, pady=8, sticky="e")
sw_show = ctk.CTkSwitch(app, text="👁 Εμφάνιση", onvalue="", offvalue="•", command=show)
sw_show.select()
sw_show.grid(row=6, column=1, padx=10, pady=8, sticky="w")

# γραμματοσειρά "κώδικα": όλα τα γράμματα έχουν ίδιο πλάτος, ξεχωρίζουν l / 1 / I
ent_pass = ctk.CTkEntry(app, width=320, height=44, font=("Consolas", 18), justify="center",
                        placeholder_text="το password σου")
ent_pass.grid(row=7, column=0, columnspan=2, pady=(15, 5))

bar = ctk.CTkProgressBar(app, width=320, height=10)
bar.set(0)
bar.grid(row=8, column=0, columnspan=2, pady=(5, 0))
lbl_info = ctk.CTkLabel(app, text="", text_color="gray")
lbl_info.grid(row=9, column=0, columnspan=2)

btn_copy = ctk.CTkButton(app, text="📋 Copy", command=copy, width=150, height=34, corner_radius=17)
btn_copy.grid(row=10, column=0, padx=5, pady=8, sticky="e")
ctk.CTkButton(app, text="🔒 Encrypt ↓", command=encrypt, width=150, height=34,
              corner_radius=17).grid(row=10, column=1, padx=5, pady=8, sticky="w")

ent_enc = ctk.CTkEntry(app, width=320, height=44, font=("Consolas", 18), justify="center",
                       text_color="orange", placeholder_text="κρυπτογραφημένο")
ent_enc.grid(row=11, column=0, columnspan=2, pady=5)

ctk.CTkButton(app, text="🔓 Decrypt ↑", command=decrypt, width=150, height=34,
              corner_radius=17).grid(row=12, column=0, padx=5, pady=8, sticky="e")
ctk.CTkButton(app, text="🧹 Clear", command=clear, width=150, height=34, corner_radius=17,
              fg_color="gray40", hover_color="gray30").grid(row=12, column=1, padx=5, pady=8, sticky="w")

ctk.CTkLabel(app, text="Ιστορικό", font=("Arial", 14, "bold")).grid(row=13, column=0, columnspan=2, pady=(15, 0))
lbl_hist = ctk.CTkLabel(app, text="", font=("Consolas", 14), justify="left")
lbl_hist.grid(row=14, column=0, columnspan=2)

app.mainloop()
