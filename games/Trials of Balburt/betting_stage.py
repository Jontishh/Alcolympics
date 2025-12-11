import pygame
import ToB_common as ToB
from fog_renderer import create_fog_renderer
import ToB_game as ToBg

def run_betting_stage(clock):
    """
    Run the betting stage of the game.
    
    Returns:
        bool: True if player wants to continue to combat stage, False if quitting
    """
    render_fog = create_fog_renderer()
    current_player_idx = 0
    current_bet = ""
    running = True
    continue_to_next = False
    
    ToBg.__print_players()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                # Space to continue to combat stage (after all players have bet)
                if event.key == pygame.K_SPACE and current_player_idx >= ToBg.num_players:
                    continue_to_next = True
                    running = False
                # Handle number keys for bet input
                if pygame.K_0 <= event.key <= pygame.K_9:
                    current_bet += chr(event.key)
                # Handle backspace and enter
                elif event.key == pygame.K_BACKSPACE:
                    current_bet = current_bet[:-1]
                elif event.key == pygame.K_RETURN:
                    if current_player_idx < ToBg.num_players:
                        player_name = ToBg.players[current_player_idx]
                        if ToBg.place_bet(player_name, current_bet):
                            current_player_idx += 1
                            current_bet = ""
                        else:
                            current_bet = ":("  # :( on invalid bet                
        
        ToB.screen.fill((30, 30, 30))        

        ToBg.render_players()
        
        # Outermost rectangle
        rect_width, rect_height = 1000, 300
        x = (ToB.screen.get_width() - rect_width) // 2
        y = 100
        pygame.draw.rect(ToB.screen, (50, 50, 50), (x, y, rect_width, rect_height))
        
        if (current_player_idx < ToBg.num_players):
            # Prompt text        
            prompt = f"{ToBg.players[current_player_idx]}, place your bet!"
            TS_prompt = ToB.fonts[1].render(prompt, True, (255, 255, 0))
            TR_prompt = TS_prompt.get_rect(midtop=(x + rect_width // 2, y+20))
            ToB.screen.blit(TS_prompt, TR_prompt)
            
            # Text input box
            pygame.draw.rect(ToB.screen, (5, 5, 5), (x + rect_width // 4, y + rect_height // 2 - 20, rect_width // 2, rect_height // 2))
            TS_bet = ToB.fonts[1].render(current_bet, True, (255, 255, 0))
            TR_bet = TS_bet.get_rect(midtop=(x + rect_width // 2, y + rect_height // 2))
            ToB.screen.blit(TS_bet, TR_bet)
        else:
            TS_done = ToB.fonts[1].render("[Press SPACE to continue]", True, (255, 255, 0))
            TR_done = TS_done.get_rect(midtop=(x + rect_width // 2, y + rect_height // 2))
            ToB.screen.blit(TS_done, TR_done)
            
        render_fog()
        pygame.display.flip()
        clock.tick(60)
    
    return continue_to_next