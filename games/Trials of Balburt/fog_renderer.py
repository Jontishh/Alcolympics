import pygame
import ToB_common as ToB

def create_fog_renderer():
    """
    Creates a fog renderer function with its own state.
    
    Returns:
        function: A render_fog function that can be called to render fog on the screen
    """
    I_fog = pygame.image.load(ToB.IMAGE_DIR / "fog.png").convert_alpha()
    fog_texture_size = (ToB.DISPLAY_W*5, ToB.DISPLAY_H)
    I_fog = pygame.transform.scale(I_fog, fog_texture_size)
    I_fog.set_alpha(180)
    
    fog_x = ToB.DISPLAY_W*4
    
    def render_fog():
        nonlocal fog_x
        fog_x = (fog_x - 0.8) % fog_texture_size[0]
        
        ToB.screen.blit(I_fog, (fog_x, 0))
        ToB.screen.blit(I_fog, (fog_x - fog_texture_size[0], 0))
    
    return render_fog