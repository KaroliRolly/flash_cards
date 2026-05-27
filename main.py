from tkinter import *
from tkinter import messagebox
import pandas
import random

WITHE = '#F5EEDC'

RED = '#FA7070'
DRED = "#BE5E5E"

GREEN = "#AFE7AD"
DGREEN = "#86AA84"

data = pandas.read_csv('./data/french_words.csv')
current_word = ''

def restart_check():
    is_ok = messagebox.askokcancel(
        title='Restart Progress',
        message='Do you want to mark all words as not learned?'
    )
    
    if is_ok:
        # Change all Checked values to 'no'
        data['Checked'] = 'no'
        
        # Save changes to csv
        data.to_csv('./data/french_words.csv', index=False)
        
        messagebox.showinfo(
            title='Restarted',
            message='All words were marked as not learned.'
        )

def check():
    global current_word
    # Change Checked from 'no' to 'yes'
    data.loc[data.French == current_word, 'Checked'] = 'yes'
    # Save changes to csv
    data.to_csv('./data/french_words.csv', index=False)
    # Next word
    new_word()

def new_word():
    global current_word
    title_btn.config(text='Translate the word')
    canvas.itemconfig(card, image=card_front_img)
    unchecked_words = data[data.Checked == 'no']# todas las palabras que no han sido aprendidas
    if unchecked_words.empty:# si ya no hay palabras por aprender
        messagebox.showinfo(
            title='Completed',
            message='You learned all words!'
        )
        return
    current_word = random.choice(
        unchecked_words['French'].tolist()
    )
    flip_card()

def flip_card():
    global current_word
    question = current_word
    answer = data.loc[data.French == question, 'English'].item()
    canvas.itemconfig(language, text='French')
    canvas.itemconfig(word, text=question)
    window.after(
        10000,
        lambda: (
            title_btn.config(text='Answer'),
            canvas.itemconfig(language, text='English'),
            canvas.itemconfig(word, text=answer),
            canvas.itemconfig(card, image=card_back_img)
        )
    )

# ------------------------------------------------------------------------------------- UI
window = Tk()
window.title('Flash Cards')
window.minsize(840,710)
window.maxsize(840,710)
window.config(padx=20,pady=20, background=WITHE)

# ------------------------------------------------------------------------------------- CARD
canvas = Canvas(width=800, height=526)
card_back_img = PhotoImage(file='./images/card_back.png')
card_front_img = PhotoImage(file='./images/card_front.png')
card = canvas.create_image(400, 263, image=card_front_img)

language= canvas.create_text(400,150,text='title', font=('arial',30,'italic'))
word = canvas.create_text(400,263,text='answer', font=('arial',40))

canvas.config(bg=WITHE, highlightthickness=0)
canvas.grid(column=0,row=1, columnspan=3, pady=10)

# ------------------------------------------------------------------------------------- LABELS
restart_btn = Button(text='Restart', 
                   font=('Arial',10,'bold'),
                   activebackground=WITHE,
                   command=restart_check)
restart_btn.place(x=0,y=0)

title_btn = Button(text='Click here to start', 
                   font=('Arial',20,'bold'),
                   activebackground=WITHE, 
                   background=WITHE,relief='flat',
                   command=new_word)
title_btn.grid(column=0,row=0,columnspan=3)

declined_btn = Button(text='✗', 
                      font=('Arial',20),
                      width=3,
                      activebackground=DRED,
                      background=RED,
                      command=new_word)
declined_btn.grid(column=0,row=2, pady=10)

pass_btn = Button(text='✓', 
                  font=('Arial',20),
                  width=3,
                  activebackground=DGREEN,
                  background=GREEN,
                  command=check)
pass_btn.grid(column=2,row=2)

window.mainloop()