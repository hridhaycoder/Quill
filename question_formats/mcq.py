from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Label


class ButtonsApp(App):

    CSS = """
    Screen {
        align: center middle;
    }
    Vertical {
        width: auto;
        height: auto;
        border: solid green;
        padding: 1 2;
    }
    Label {
        width: 100%;
        text-align: center;
        margin-bottom: 1;
    }
    Horizontal {
        height: auto;
        width: auto;
        margin-bottom: 1;
    }
    Horizontal Button {
        width: auto;
        margin: 0 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Label(self.question, id="status")

            with Horizontal():
                yield Button(f"A. {self.choices[0]}", id="a")
                yield Button(f"B. {self.choices[1]}", id="b")

            with Horizontal():
                yield Button(f"C. {self.choices[2]}", id="c")
                yield Button(f"D. {self.choices[3]}", id="d")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == self.answer:
            self.exit("You got it correct!")
        else:
            self.exit("You got it wrong.")

def question(question, choices, answer):
    app = ButtonsApp()
    app.question = question
    app.choices = choices
    app.answer = answer
    result = app.run()
    print(result)

if __name__ == "__main__":
    question("What's the definition of greed",
             ["to be happy",
              "to take money because you want it",
              "to be jealous", 
              "to be nice"],
             "b")