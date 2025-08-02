class Card:
    def __init__(self, num, shape, color, filling):
        self.num = num  # 1/2/3
        self.shape = shape  # rhombus/wave/ellipse
        self.color = color  # red/green/purple
        self.filling = filling  # empty/striped/solid

    #Card as a string
    def __str__(self):
        return f"{self.num}-{self.shape}-{self.color}-{self.filling}".ljust(25)