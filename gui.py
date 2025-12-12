from tkinter import *

FONT = ("Arial", 20, "italic")
THEME_COLOR = "#375362"

def test_command():
    print("clicked!")

class QuizGui:

    def __init__(self):
        self.true_img = None
        self.false_img = None
        self.label_score = None
        self.canvas = None
        self.question_text = None
        self.button_false = None
        self.button_true = None
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR, padx=20, pady=20)
        self.initialise_score()
        self.initialise_canvas()
        self.add_buttons()

        self.window.mainloop()

    def initialise_score(self):
        self.label_score = Label(text="Score: 0", bg=THEME_COLOR, fg="white")
        self.label_score.grid(column=1, row=0, pady=(0, 20))

    def initialise_canvas(self):
        self.canvas = Canvas(width=300, height=250, highlightthickness=0)
        self.question_text = self.canvas.create_text(150, 125, text="Test questions?", font=FONT)
        self.canvas.grid(column=0, row=1, columnspan=2, pady=(0, 20))

    def add_buttons(self):
        self.true_img = PhotoImage(file="./images/true.png")
        self.button_true = Button(image=self.true_img, command=test_command, highlightthickness=0)
        self.button_true.grid(column=0, row=2)

        self.false_img = PhotoImage(file="./images/false.png")
        self.button_false = Button(image=self.false_img, command=test_command, highlightthickness=0)
        self.button_false.grid(column=1, row=2)

