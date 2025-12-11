import good_dice_game as DG
from utility.state_classes import GameSession, GameStats

def start_game(gamesession: GameSession):
    GAME = DG.HoodDiceGame(gamesession.players)
    game_results = GAME.play_game()  # returns a dict of results per player
    
    # Update session stats
    for player, stats in game_results.items():
        if player not in gamesession.stats:
            gamesession.stats[player] = GameStats()
        gs = gamesession.stats[player]
        gs.klunkar_druckna += stats.get('klunkar_druckna', 0)
        gs.klunkar_givna += stats.get('klunkar_givna', 0)
        gs.Ws += stats.get('Ws', 0)
        gs.Ls += stats.get('Ls', 0)
        gs.games_played += 1
    
    return gamesession.stats
