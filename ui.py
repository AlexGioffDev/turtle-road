from turtle import Turtle


class UI(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.level = 1
        self.goto((-500, 500))
        self.write_text()

    def upgrade_level(self):
        self.level += 1
        self.write_text()

    def write_text(self):
        self.clear()
        self.write(
            f"Level: {
                self.level}",
            align="center",
            font=(
                "courier",
                24,
                "normal"))

    def reset(self):
        self.level = 1
        self.write_text()
