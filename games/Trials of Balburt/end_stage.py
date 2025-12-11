import pygame
import ToB_common as ToB
import ToB_game as ToBg
from fog_renderer import create_fog_renderer

def run_end_stage(mixer,clock):
    """
    Run the intro stage of the game.
    
    Returns:
        bool: True if player wants to continue to betting stage, False if quitting
    """
    mixer.music.load(ToB.SOUND_DIR / "angel.mp3")
    mixer.music.set_volume(0.70)
    mixer.music.play(-1)

    I_grav = pygame.image.load(ToB.IMAGE_DIR / "grav" / "abbegrav.png").convert_alpha()
    I_grav = pygame.transform.scale(I_grav, (I_grav.get_width() * 2, I_grav.get_height() * 2))
    IR_grav = I_grav.get_rect(center=(ToB.DISPLAY_W//2, ToB.DISPLAY_H//3))
    
    ToBg.get_winners()
    
    render_fog = create_fog_renderer()
    
    kc = ToB.balburt_killcount
    
    running = True
    continue_to_next = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:                    
                    running = False

        ToB.screen.fill((30, 30, 30))                
        ToB.screen.blit(I_grav, IR_grav)
        
        # Render score top right
        TS_kc = ToB.fonts[1].render("Score: " + str(ToB.balburt_killcount), True, (255, 255, 255))
        TR_kc = TS_kc.get_rect(topright=(ToB.DISPLAY_W-10, 10))
        ToB.screen.blit(TS_kc, TR_kc)
        
        # Render prizes top left
        TS_1pris = ToB.fonts[0].render("1a plats: 10 klunkar", True, (255, 255, 255))
        TR_1pris = TS_1pris.get_rect(topleft=(10, 10))
        ToB.screen.blit(TS_1pris, TR_1pris)
        ## --- ##         
        TS_2pris = ToB.fonts[0].render("2a plats: 5 klunkar", True, (255, 255, 255))
        TR_2pris = TS_2pris.get_rect(topleft=(10, 40))
        ToB.screen.blit(TS_2pris, TR_2pris)
        ## --- ## 
        TS_3pris = ToB.fonts[0].render("3e plats: 1 klunk", True, (255, 255, 255))
        TR_3pris = TS_3pris.get_rect(topleft=(10, 70))
        ToB.screen.blit(TS_3pris, TR_3pris)

        # Render "press any key to continue" bottom center
        TS_pressanykey = ToB.fonts[1].render(("[Press SPACE to exit]"), True, (255, 255, 0))
        TR_pressanykey = TS_pressanykey.get_rect(center=(ToB.DISPLAY_W // 2, 5 * ToB.DISPLAY_H // 6))  
        ToB.screen.blit(TS_pressanykey,TR_pressanykey)
        
        render_fog()
        ToBg.render_winners()
        
        pygame.display.flip()
        clock.tick(60)
    
    # Give all players Ws or Ls and update klunkar_givna
    for player in ToBg.game_stats.keys():
        ToBg.game_stats[player].games_played += 1
        if player not in [winner[0] for winner in ToBg.__winners]:
            ToBg.game_stats[player].Ls += 1
            
    for i, (top3, diff) in enumerate(ToBg.__winners):
        if i == 0:
            ToBg.game_stats[top3].Ws += 1
            ToBg.game_stats[top3].klunkar_givna = 10
        elif i == 1:
            ToBg.game_stats[top3].Ws += 1
            ToBg.game_stats[top3].klunkar_givna = 5
        elif i == 2:
            ToBg.game_stats[top3].Ws += 1
            ToBg.game_stats[top3].klunkar_givna = 1
        else:
            assert False, "This should never happen"                
        
    return continue_to_next