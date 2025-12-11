try:
    from utility.state_classes import GameSession, GameStats
except ImportError:
    # Fallback for standalone testing
    class GameSession:
        def __init__(self):
            self.players = ["TestPlayer"]
            self.stats = {"TestPlayer": GameStats()}
    class GameStats:
        def __init__(self):
            self.klunkar_druckna = 0
            self.klunkar_givna = 0
            self.Ws = 0
            self.Ls = 0
            self.games_played = 0
import random

def start_game(gamesession: GameSession):
    selected_player = gamesession.players[random.randint(0, len(gamesession.players)-1)]
    
    # game loop
    game = True
    nos = 0
    klunks = 0
    while(game):
        answer = input(f"{selected_player}, wanna play drink the beer? (yes/no): ")
        if answer.lower() == "yes":
            print(f"{selected_player} drinks the beer! 🍺 (drink x klunks)")
            klunks = input(f"how many klunks did you drink: ")
            klunks = int(klunks)
            game = False           
        else:
            nos += 1
            print(f"{selected_player} chose not to drink.")

            if nos >= 2:
                print(f"{selected_player} Gameover")
                game = False
    
    # reporting stats

    game_stats_dict = {}
    for p in gamesession.players:
        game_stats_dict[p] = GameStats()

    
    game_stats_dict[selected_player].klunkar_druckna += klunks
    game_stats_dict[selected_player].games_played += 1
    if klunks > 0:
        game_stats_dict[selected_player].Ws += 1
    else:
        game_stats_dict[selected_player].Ls += 1
    
    return game_stats_dict


if __name__ == "__main__":
    # for testing the game standalone
    players = ["Alice", "Bob", "Charlie"]
    gamesession = GameSession()

    for player in players:
        gamesession.players.append(player)
        gamesession.stats[player] = GameStats()

    res = start_game(gamesession)

    print("Game Stats:")
    for player in res.keys():
        stats = res[player]
        print(f"{player}: Klunks Drunk: {stats.klunkar_druckna}, Games Played: {stats.games_played}, Wins: {stats.Ws}, Losses: {stats.Ls}")