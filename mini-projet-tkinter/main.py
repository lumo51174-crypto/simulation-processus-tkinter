from tkinter import *
from random import randint, choice
import string

# ---------- Couleurs (theme dark + neon) ----------
BG      = "#0f0f1a"   # fond
CARD    = "#1a1a2e"   # fond des cartes
CYAN    = "#00f5d4"
PINK    = "#f15bb5"
YELLOW  = "#fee440"
GREY    = "#8d8da8"

root = Tk()
root.withdraw()  # cacher la fenetre principale
open_windows = 3


def on_window_close(win):
    """Fermer une fenetre sans fermer les autres."""
    global open_windows
    win.destroy()
    open_windows -= 1
    for w in root.winfo_children():
        try:
            w.lift()
            w.attributes('-topmost', True)
            w.after(100, lambda w=w: w.attributes('-topmost', False))
        except:
            pass
    if open_windows == 0:
        root.destroy()


def make_window(title, subtitle, color, geometry):
    """Cree une fenetre stylee avec un titre colore."""
    win = Toplevel(root, bg=BG)
    win.title(title)
    win.geometry(geometry)
    win.resizable(False, False)
    win.protocol("WM_DELETE_WINDOW", lambda: on_window_close(win))
    Label(win, text=title.upper(), font=("Segoe UI", 14, "bold"),
          bg=BG, fg=color).pack(pady=(18, 0))
    Label(win, text=subtitle, font=("Segoe UI", 9),
          bg=BG, fg=GREY).pack()
    Frame(win, bg=color, height=3, width=60).pack(pady=8)   # petite barre
    card = Frame(win, bg=CARD)                               # carte centrale
    card.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
    return win, card


# ---------- Processus A : compteur ----------
control, card_a = make_window("Processus A", "compteur chaque seconde", CYAN, "400x300+0+200")
compteur = 0
Labell = Label(card_a, text="0", font=("Consolas", 90, "bold"), bg=CARD, fg=CYAN)
Labell.pack(expand=True)


def update_counter():
    global compteur
    compteur += 1
    Labell.config(text=str(compteur))
    control.after(1000, update_counter)


update_counter()

# ---------- Processus 2 : texte aleatoire ----------
sec_widow, card_b = make_window("Processus 2", "texte aleatoire toutes les 1.5 s", PINK, "400x300+410+200")
txt_label = Label(card_b, text=" ", font=("Consolas", 34, "bold"), bg=CARD, fg=PINK)
txt_label.pack(expand=True)


def random_txt(length):
    return ''.join(choice(string.ascii_letters) for _ in range(length))


def update_text():
    txt_label.config(text=random_txt(randint(8, 10)))
    sec_widow.after(1500, update_text)


update_text()

# ---------- Processus 3 : ligne en mouvement ----------
theard_window, card_c = make_window("Processus 3", "ligne en mouvement continu", YELLOW, "400x300+820+200")
canvas = Canvas(card_c, bg=CARD, highlightthickness=0)
canvas.pack(fill=BOTH, expand=True)
x1, y1 = 0, 100
x2, y2 = 60, 100
dx = 5


def move_line():
    global x1, x2
    canvas.delete("all")
    # effet "glow" : une ligne large et sombre derriere la ligne claire
    canvas.create_line(x1, y1, x2, y2, fill="#6b5f12", width=12, capstyle=ROUND)
    canvas.create_line(x1, y1, x2, y2, fill=YELLOW, width=4, capstyle=ROUND)
    x1 += dx
    x2 += dx
    if x2 > 360:           # la ligne revient au debut avec la meme longueur
        x1, x2 = 0, 60
    theard_window.after(10, move_line)


move_line()
root.mainloop()
