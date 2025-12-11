import pygame
import random
import ToB_common as ToB
from fog_renderer import create_fog_renderer

def run_combat_stage(mixer, clock):
    """
    Run the combat stage of the game.
    """
    spawn_direction = 1
    INCREASE_DIFFICULTY_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(INCREASE_DIFFICULTY_EVENT, ToB.INCREASE_DIFFICULTY_FREQ)

    SPAWN_ENEMIES_EVENT = pygame.USEREVENT + 2
    pygame.time.set_timer(SPAWN_ENEMIES_EVENT, ToB.ENEMY_SPAWN_FREQ)

    mixer.music.load(ToB.SOUND_DIR / "isengard.mp3")
    mixer.music.set_volume(0.90)
    mixer.music.play(-1)
    
    mixer.Sound(ToB.SOUND_DIR / "warhorn.wav").play()
    
    render_fog = create_fog_renderer()
    
    time_since_death = -1
    running = True
    continue_to_next = False # TODO: set this somewhere such that a scorebord or an exit message or something is shown
    
    while running:
        TS_fps = ToB.fonts[1].render(str(int(clock.get_fps())), True, (255, 255, 255))
        TR_fps = TS_fps.get_rect(topleft=(10, 10))  

        TS_kc = ToB.fonts[1].render("Score: " + str(ToB.balburt_killcount), True, (255, 255, 255))
        TR_kc = TS_kc.get_rect(topright=(ToB.DISPLAY_W-10, 10))

        TS_difficulty = ToB.fonts[1].render("Difficulty: " + str(ToB.difficulty), True, (255, 255, 255))
        TR_difficulty = TS_difficulty.get_rect(midtop=(ToB.DISPLAY_W // 2, 10))  

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and ToB.balburt_alive == False:
                    continue_to_next = True
                    running = False
                elif event.key == pygame.K_n:
                    spawn_direction = (spawn_direction + 103) % 360
                    ToB.add_enemy(spawn_direction, 1000, ToB.balburt_pos)
                elif event.key == pygame.K_m:
                    ToB.difficulty += 1
            if event.type == INCREASE_DIFFICULTY_EVENT:
                if ToB.balburt_alive:
                    ToB.difficulty += 1
            elif event.type == SPAWN_ENEMIES_EVENT:
                if ToB.balburt_alive:
                    for i in range(ToB.difficulty):
                        if random.random() > ToB.ENEMY_SPAWN_RATE:
                            spawn_direction = (spawn_direction + 103) % 360
                            ToB.add_enemy(spawn_direction, 1000, ToB.balburt_pos)

        if ToB.balburt_rotating and ToB.balburt_angle < 90:
            ToB.balburt_angle += 2
        elif ToB.balburt_angle >= 90:
            ToB.balburt_rotating = False

        ToB.screen.fill((30, 30, 30))

        I_rotated_balburt = pygame.transform.rotate(ToB.I_balburt_original, ToB.balburt_angle)
        IR_rotated_balburt = I_rotated_balburt.get_rect(center=(ToB.DISPLAY_W // 2, ToB.DISPLAY_H // 2))
        ToB.screen.blit(I_rotated_balburt, IR_rotated_balburt)

        ToB.move_enemies()
        ToB.spin_swords()

        ToB.screen.blit(TS_fps, TR_fps)
        ToB.screen.blit(TS_kc, TR_kc)
        ToB.screen.blit(TS_difficulty, TR_difficulty)
        
        if ToB.balburt_alive == False:
            # update time since death
            time_since_death += clock.get_time()
            
            # render game over text
            TS_gameover = ToB.fonts[0].render("GAME OVER", True, (255, 40, 40))
            TS_gameover = pygame.transform.scale(TS_gameover, (800, 300))
            TR_gameover = TS_gameover.get_rect(center=(ToB.DISPLAY_W // 2, (ToB.DISPLAY_H // 3)*0.8))          
            ToB.screen.blit(TS_gameover, TR_gameover)
            
            # press space to continue text, appears after 1 second and moves up the screen
            x_pos = ToB.DISPLAY_W // 2
            y_pos = ToB.DISPLAY_H * 2 # idc somewhere offscreen
            if 2000 < time_since_death < 5000:
                y_pos = ToB.DISPLAY_H - time_since_death // 20
            elif time_since_death >= 5000:
                y_pos = ToB.DISPLAY_H - 250
             
            TS_done = ToB.fonts[1].render("[Press SPACE to continue]", True, (255, 255, 0))
            TR_done = TS_done.get_rect(midtop=(x_pos, y_pos))
            ToB.screen.blit(TS_done, TR_done)

                
        render_fog()

        pygame.display.flip()
        clock.tick(60)
        
    return continue_to_next