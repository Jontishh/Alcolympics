class GameSession:
    def __init__(self):
        self.players = []
        self.stats = {}

class GameStats:
    def __init__(self):
        self.klunkar_druckna = 0
        self.klunkar_givna = 0
        self.Ws = 0
        self.Ls = 0
        self.games_played = 0