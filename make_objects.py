class Paddle():
    color_code = {
        "blue": 150,
        "red": 175,
        "orange": 200
    }

    def __init__(self, color: str = "blue"):
        self.color = color
        self.weight = self.color_code[color]
