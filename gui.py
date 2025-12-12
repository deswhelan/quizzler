from tkinter import *
from quiz_brain import QuizBrain

FONT = ("Arial", 20, "italic")
THEME_COLOR = "#375362"

def test_command():
    print("clicked!")

class QuizGui:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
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
        self.display_score()
        self.initialise_canvas()
        self.display_next_question()
        self.add_buttons()
        self.window.mainloop()

    def display_score(self):
        self.label_score = Label(text=f"Score: {self.quiz.score}", bg=THEME_COLOR, fg="white")
        self.label_score.grid(column=1, row=0, pady=(0, 20))

    def initialise_canvas(self):
        self.canvas = Canvas(width=500, height=250, highlightthickness=0)
        self.question_text = self.canvas.create_text(250, 125, font=FONT, fill=THEME_COLOR, width=480)
        self.canvas.grid(column=0, row=1, columnspan=2, pady=50)

    def add_buttons(self):
        self.true_img = PhotoImage(file="./images/true.png")
        self.button_true = Button(image=self.true_img, command= lambda: self.handle_answer("True"), highlightthickness=0)
        self.button_true.grid(column=0, row=2)

        self.false_img = PhotoImage(file="./images/false.png")
        self.button_false = Button(image=self.false_img, command= lambda: self.handle_answer("False"), highlightthickness=0)
        self.button_false.grid(column=1, row=2)

    def display_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            question_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=question_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You have completed the quiz!")
            self.button_true.config(state="disabled")
            self.button_false.config(state="disabled")

    def handle_answer(self, answer: str):
        is_correct = self.quiz.check_answer(answer)
        self.indicate_answer_accuracy(is_correct)
        self.display_score()
        self.window.after(1000, self.display_next_question)

    def indicate_answer_accuracy(self, is_correct):
        background_colour = "green" if is_correct else "red"
        self.update_background_colour(background_colour)

    def update_background_colour(self, colour):
        self.canvas.config(bg=colour)
        self.window.update()