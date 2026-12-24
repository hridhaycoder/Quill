from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Label, Input


class TrueFalseApp(App):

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

            with Horizontal():
                yield Button("True", id="true")
                yield Button("False", id="false")

            


    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == self.answer:

            if event.button.id == "false":
                explanation = Input(placeholder="Explain your answer")
                self.query_one(Vertical).mount(explanation)
                explanation.focus()
            else:
                self.exit("You got it correct")
                
        else:
            self.exit("You got it wrong")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.exit(f"You got it correct! Explanation: {event.value}")


def question(question, answer):
    app = TrueFalseApp()
    app.question = question
    app.answer = answer
    result = app.run()
    print(result)

if __name__ == "__main__":
    question("Is the sky blue","false")