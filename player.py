class Player:
    def __init__(self):
        self.score = 0

    def add_score(self):
        self.score += 1

    def reset(self):
        self.score = 0
