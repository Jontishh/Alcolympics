import pygame
import ToB_common as ToB
from fog_renderer import create_fog_renderer

def run_intro_stage(mixer, clock):
    """
    Run the intro stage of the game.
    
    Returns:
        bool: True if player wants to continue to betting stage, False if quitting
    """
    mixer.music.load(ToB.SOUND_DIR / "barda_disco.mp3")
    mixer.music.set_volume(0.70)
    mixer.music.play(-1)
    
    I_knightBG = pygame.image.load(ToB.IMAGE_DIR / "knight.jpg").convert_alpha()
    I_knightBG = pygame.transform.scale(I_knightBG, (ToB.DISPLAY_W, ToB.DISPLAY_H))
    I_knightBG.set_alpha(170)
    IR_knightBG = I_knightBG.get_rect(topleft=(0, 0))
    
    I_logo = pygame.image.load(ToB.IMAGE_DIR / "logo2.png").convert_alpha()
    IR_logo = I_logo.get_rect(center=(ToB.DISPLAY_W//2, ToB.DISPLAY_H//3))
    
    render_fog = create_fog_renderer()
    
    running = True
    continue_to_next = False
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                continue_to_next = True
                running = False

        ToB.screen.fill((30, 30, 30))        
        ToB.screen.blit(I_logo, IR_logo)
            
        TS_pressanykey = ToB.fonts[1].render(("[Press Any Key]"), True, (255, 255, 0))
        TR_pressanykey = TS_pressanykey.get_rect(center=(ToB.DISPLAY_W // 2, 2 * ToB.DISPLAY_H // 3))  
        ToB.screen.blit(TS_pressanykey,TR_pressanykey)
        
        render_fog()
        
        pygame.display.flip()
        clock.tick(60)
    
    return continue_to_next