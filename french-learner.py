from tkinter import *
from PIL import Image, ImageTk
import pandas as pd
import random

# ---------------------------- DATA HANDLING ------------------------------- #
try:
    # Load progress file if exists
    data = pd.read_csv("/storage/emulated/0/flash-card-project-start/data/words_to_learn.csv")
except FileNotFoundError:
    # Otherwise start fresh
    data = pd.read_csv("/storage/emulated/0/flash-card-project-start/data/french_words.csv")

to_learn = data.to_dict(orient="records")
current_card = {}

# ---------------------------- FUNCTIONS ------------------------------- #
def next_card():
    """Show a random French word"""
    global current_card, flip_timer
    window.after_cancel(flip_timer)  # cancel previous flip timer
    
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(card_bg, image=card_front)
    
    flip_timer = window.after(3000, flip_card)  # flip in 3s

def flip_card():
    """Flip to English translation"""
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
    canvas.itemconfig(card_bg, image=card_back)

def known_word():
    """Remove word from learning list & save progress"""
    to_learn.remove(current_card)
    pd.DataFrame(to_learn).to_csv("/storage/emulated/0/flash-card-project-start/data/words_to_learn.csv", index=False)
    next_card()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Flashy Cards")
BACKGROUND_COLOR = "#B1DDC6"
window.config(padx=150, pady=800, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, flip_card)

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_front = ImageTk.PhotoImage(file="/storage/emulated/0/flash-card-project-start/images/card_front.png")
card_back = ImageTk.PhotoImage(file="/storage/emulated/0/flash-card-project-start/images/card_back.png")
card_bg = canvas.create_image(400, 263, image=card_front)

# ---- Text positions kept SAME as original ----
card_title = canvas.create_text(380, 82, text="", font=("Arial", 10, "italic"))
card_word = canvas.create_text(380, 300, text="", font=("Arial", 15, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

# Buttons same place as before
cross_img = PhotoImage(file="/storage/emulated/0/flash-card-project-start/images/wrong.png")
unknown_button = Button(image=cross_img, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)

tick_img = PhotoImage(file="/storage/emulated/0/flash-card-project-start/images/right.png")
known_button = Button(image=tick_img, highlightthickness=0, command=known_word)
known_button.grid(row=1, column=1)

next_card()

window.mainloop()