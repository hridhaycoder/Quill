from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Label, Input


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
    Input{
        width:42;
    }

    """

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Label(self.question, id="status")
            yield Input("Enter the right word(s)")
            


    def on_input_submitted(self, event: Input.Submitted) -> None:
        word = event.value
        parsed_word = word.lower()
        symbols = "!@#$%^&*()<>?:{|[\\;',./' "

        for char in symbols:
            parsed_word = parsed_word.replace(char, "")

        if parsed_word == self.answer:
            self.exit("You got it correct")
        else:
            self.exit("You got it wrong")



def question(question, answer):
    app = ButtonsApp()
    app.question = question
    answer = answer.lower()
    app.answer = answer
    result = app.run()
    print(result)

if __name__ == "__main__":
    question("Is the sky ____?","blue")