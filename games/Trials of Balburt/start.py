import pygame
import sys
import ToB_common as ToB
import ToB_game as ToBg
from intro_stage import run_intro_stage
from betting_stage import run_betting_stage
from combat_stage import run_combat_stage
from end_stage import run_end_stage

def start_game(gamesession):
    # Initialisations
    ToB.ToBinit() 
    ToB.initBalburt()
    ToB.initEntities()
    ToBg.init_game(gamesession)

    # General stuff
    mixer = ToB.setupSound(pygame)
        
    clock = pygame.time.Clock()
    
    game_bool = True # if the game should continue to the next stage or quit 
    
    # Run intro stage
    game_bool = run_intro_stage(mixer, clock)
    
    if not game_bool:
        pygame.quit()
        if __name__ == "__main__":
            sys.exit()
        return ToB.game_stats
    
    # Run betting stage
    game_bool = run_betting_stage(clock)
    
    if not game_bool:
        pygame.quit()
        if __name__ == "__main__":
            sys.exit()
        return ToB.game_stats
    
    mixer.music.stop()  # Stop barda-disco
    
    # Run combat stage
    game_bool = run_combat_stage(mixer, clock)
    
    if not game_bool:
        pygame.quit()
        if __name__ == "__main__":
            sys.exit()
        return ToB.game_stats
    
    game_bool = run_end_stage(mixer,clock)
    
    mixer.music.stop()  # Stop isengard-music
    
    pygame.quit()
    if __name__ == "__main__":
        sys.exit()
        
    for player in ToBg.game_stats:
        print(f"{player}: (games_played {ToBg.game_stats[player].games_played}, "
              f"klunkar_druckna {ToBg.game_stats[player].klunkar_druckna}, "
              f"klunkar_givna {ToBg.game_stats[player].klunkar_givna}, "
              f"Wins {ToBg.game_stats[player].Ws}, "
              f"Loses {ToBg.game_stats[player].Ls})")

    return ToBg.game_stats

if __name__ == "__main__":
    start_game(None)