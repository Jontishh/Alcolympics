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

import pygame
import random
import sys
import os
import math

# Enable vsync to reduce tearing (requires pygame-ce/SDL2)
os.environ.setdefault("SDL_VIDEO_VSYNC", "1")

# Game Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 450
FPS = 60

# Colors
SKY_BLUE = (135, 206, 235)
GROUND_GREEN = (34, 139, 34)
PLAYER_COLOR_1 = (255, 100, 100)  # Red frame 1
PLAYER_COLOR_2 = (255, 150, 150)  # Light red frame 2
OBSTACLE_COLOR = (139, 69, 19)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER = (100, 160, 210)

# Game Physics
GRAVITY = 0.8
MIN_JUMP_STRENGTH = -20
MAX_JUMP_STRENGTH = -30
JUMP_CHARGE_RATE = 0.3
PLAYER_SPEED = 5
SCROLL_SPEED = 4
GROUND_HEIGHT = 350
PLAYER_GROUND_OFFSET = -100  # Negative raises the player above the ground line; tweak as needed


class Player:
    """Player character that runs and jumps"""
    
    def __init__(self, x, ground_y):
        self.x = x
        self.ground_y = ground_y  # Store ground position
        
        # Load sprite images
        import os
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        sprite_right_original = pygame.image.load(os.path.join(assets_path, 'abbe_rightfoot.png')).convert_alpha()
        sprite_left_original = pygame.image.load(os.path.join(assets_path, 'abbe_leftfoot.png')).convert_alpha()
        
        # Scale sprites to reasonable size (adjust scale factor as needed)
        scale_factor = 0.3  # Adjust this to make character bigger or smaller
        new_width = int(sprite_right_original.get_width() * scale_factor)
        new_height = int(sprite_right_original.get_height() * scale_factor)
        
        self.sprite_right = pygame.transform.scale(sprite_right_original, (new_width, new_height))
        self.sprite_left = pygame.transform.scale(sprite_left_original, (new_width, new_height))
        
        # Get dimensions from scaled sprite
        self.width = self.sprite_right.get_width()
        self.height = self.sprite_right.get_height()
        
        # Set initial position at ground
        self.y = self.ground_y
        
        self.velocity_y = 0
        self.is_jumping = False
        
        # Variable jump mechanics
        self.is_charging_jump = False
        self.jump_charge = 0
        
        # Animation
        self.animation_frame = 0
        self.animation_speed = 10
        self.animation_counter = 0
        
    def start_jump_charge(self):
        """Start charging a jump"""
        if not self.is_jumping and not self.is_charging_jump:
            self.is_charging_jump = True
            self.jump_charge = MIN_JUMP_STRENGTH
    
    def charge_jump(self):
        """Increase jump charge while space is held"""
        if self.is_charging_jump:
            self.jump_charge -= JUMP_CHARGE_RATE
            if self.jump_charge < MAX_JUMP_STRENGTH:
                self.jump_charge = MAX_JUMP_STRENGTH
    
    def release_jump(self):
        """Execute the jump with current charge"""
        if self.is_charging_jump:
            self.velocity_y = self.jump_charge
            self.is_jumping = True
            self.is_charging_jump = False
            self.jump_charge = 0
    
    def update(self):
        """Update player position and animation"""
        # Apply gravity
        self.velocity_y += GRAVITY
        self.y += self.velocity_y
        
        # Ground collision
        if self.y >= self.ground_y:
            self.y = self.ground_y
            self.velocity_y = 0
            self.is_jumping = False
        
        # Update animation (simple 2-frame run cycle)
        self.animation_counter += 1
        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            self.animation_frame = 1 - self.animation_frame  # Toggle between 0 and 1
    
    def draw(self, screen):
        """Draw the player with sprite animation"""
        # Use alternating sprites for running animation
        current_sprite = self.sprite_right if self.animation_frame == 0 else self.sprite_left
        screen.blit(current_sprite, (self.x, self.y))
        
        # Show jump charge indicator
        if self.is_charging_jump:
            charge_percent = abs((self.jump_charge - MIN_JUMP_STRENGTH) / (MAX_JUMP_STRENGTH - MIN_JUMP_STRENGTH))
            bar_height = int(30 * charge_percent)
            pygame.draw.rect(screen, WHITE, (self.x - 10, self.y - 5, 5, 30), 1)
            pygame.draw.rect(screen, (255, 255, 0), (self.x - 9, self.y + 30 - bar_height - 5, 3, bar_height))

        # Draw oval hitbox outline for debugging
        ellipse_center, rx, ry, ellipse_rect = self.get_hit_ellipse()
        pygame.draw.ellipse(screen, (255, 0, 0), ellipse_rect, 2)
    
    def get_hit_ellipse(self):
        """Get oval hitbox as (center, rx, ry, rect)"""
        hit_width_scale = 0.56   # 56% of sprite width (70% * 0.8)
        hit_height_scale = 0.68  # 68% of sprite height (85% * 0.8)
        ellipse_width = self.width * hit_width_scale
        ellipse_height = self.height * hit_height_scale
        rx = ellipse_width / 2
        ry = ellipse_height / 2
        center_x = self.x + self.width / 2
        center_y = self.y + self.height / 2
        ellipse_rect = pygame.Rect(0, 0, ellipse_width, ellipse_height)
        ellipse_rect.center = (center_x, center_y)
        return (center_x, center_y), rx, ry, ellipse_rect


def ellipse_rect_collision(center, rx, ry, rect):
    """Check collision between an axis-aligned ellipse and a rectangle"""
    cx, cy = center
    closest_x = max(rect.left, min(cx, rect.right))
    closest_y = max(rect.top, min(cy, rect.bottom))
    dx = (cx - closest_x) / rx
    dy = (cy - closest_y) / ry
    return dx * dx + dy * dy <= 1

class Background:
    """Scrolling background with parallax effect"""
    
    def __init__(self, screen_width, screen_height):
        # Load background image
        import os
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        bg_original = pygame.image.load(os.path.join(assets_path, 'Background.png')).convert()
        
        # Scale background to fit screen height exactly
        original_height = bg_original.get_height()
        original_width = bg_original.get_width()
        
        # Calculate scale factor to match screen height
        scale_factor = screen_height / original_height
        new_width = int(original_width * scale_factor)
        new_height = int(original_height * scale_factor)
        
        self.bg_image = pygame.transform.scale(bg_original, (new_width, new_height))
        self.bg_width = self.bg_image.get_width()
        self.screen_width = screen_width
        self.scroll_offset = 0
        
    def update(self, scroll_speed):
        """Update background scrolling with dynamic speed"""
        self.scroll_offset += scroll_speed
        # Reset offset when it exceeds the background width (for seamless looping)
        if self.scroll_offset >= self.bg_width:
            self.scroll_offset = 0
    
    def draw(self, screen):
        """Draw the scrolling background"""
        # Calculate positions for seamless scrolling
        x_offset = -(self.scroll_offset % self.bg_width)
        
        # Draw background image twice for seamless loop
        screen.blit(self.bg_image, (x_offset, 0))
        screen.blit(self.bg_image, (x_offset + self.bg_width, 0))
        
        # If we need a third tile to fill the screen
        if x_offset + self.bg_width * 2 < self.screen_width:
            screen.blit(self.bg_image, (x_offset + self.bg_width * 2, 0))


class Obstacle:
    """Base obstacle class"""
    
    def __init__(self, x, y, width, height, image=None, obstacle_type=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.obstacle_type = obstacle_type
        
    def update(self, scroll_speed):
        """Move obstacle left (world scrolling)"""
        self.x -= scroll_speed
    
    def draw(self, screen):
        """Draw the obstacle"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            # Fallback rectangle
            pygame.draw.rect(screen, OBSTACLE_COLOR, (self.x, self.y, self.width, self.height))
            for i in range(3):
                pygame.draw.line(screen, (100, 50, 10), (self.x, self.y + i * 10), (self.x + self.width, self.y + i * 10), 1)
        
        # Draw hitbox outline for image-based obstacles
        if self.image and self.obstacle_type in ['bruce', 'fabiano', 'mange']:
            center, rx, ry, ellipse_rect = self.get_hit_ellipse()
            pygame.draw.ellipse(screen, (255, 0, 0), ellipse_rect, 2)
    
    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def get_hit_ellipse(self):
        """Get oval hitbox as (center, rx, ry, rect) for image-based obstacles"""
        # Reduce hitbox by 20% for image-based obstacles
        hit_width_scale = 0.512  # 51.2% of obstacle width (64% * 0.8)
        hit_height_scale = 0.576 # 57.6% of obstacle height (72% * 0.8)
        ellipse_width = self.width * hit_width_scale
        ellipse_height = self.height * hit_height_scale
        rx = ellipse_width / 2
        ry = ellipse_height / 2
        center_x = self.x + self.width / 2
        center_y = self.y + self.height / 2
        ellipse_rect = pygame.Rect(0, 0, ellipse_width, ellipse_height)
        ellipse_rect.center = (center_x, center_y)
        return (center_x, center_y), rx, ry, ellipse_rect
    
    def is_off_screen(self):
        """Check if obstacle is off screen"""
        return self.x + self.width < 0


class BouncingObstacle(Obstacle):
    """Vertical ranging, rotating obstacle for mange"""

    def __init__(self, x, image, vertical_top, vertical_bottom, angular_speed=3, phase=None):
        width, height = image.get_size()
        mid_y = (vertical_top + vertical_bottom) / 2
        super().__init__(x, mid_y, width, height, image, 'mange')
        self.base_image = image
        self.angle = 0
        self.angular_speed = angular_speed
        self.vertical_top = vertical_top
        self.vertical_bottom = vertical_bottom
        self.vertical_amplitude = (vertical_bottom - vertical_top) / 2
        self.vertical_mid = mid_y
        self.vertical_speed = 0.05
        self.phase = phase if phase is not None else random.uniform(0, math.pi * 2)

    def update(self, scroll_speed):
        """Move left, sweep vertically across the full allowed range, and rotate"""
        # Horizontal scroll
        self.x -= scroll_speed

        # Vertical sweep using sine to cover the entire range
        self.phase += self.vertical_speed
        self.y = self.vertical_mid + math.sin(self.phase) * self.vertical_amplitude

        # Rotation around center
        self.angle = (self.angle + self.angular_speed) % 360
        center = (self.x + self.width / 2, self.y + self.height / 2)
        rotated = pygame.transform.rotate(self.base_image, self.angle)
        rotated_rect = rotated.get_rect(center=center)
        self.image = rotated
        self.width = rotated_rect.width
        self.height = rotated_rect.height
        self.x = rotated_rect.x
        self.y = rotated_rect.y

    def get_hit_ellipse(self):
        """Circular hitbox scaled down for mange"""
        radius = min(self.width, self.height) * 0.35  # 30% smaller than sprite footprint
        ellipse_rect = pygame.Rect(0, 0, radius * 2, radius * 2)
        ellipse_rect.center = (self.x + self.width / 2, self.y + self.height / 2)
        return ellipse_rect.center, radius, radius, ellipse_rect


def create_obstacle(x, screen_width, screen_height, ground_height, assets_path, seconds_survived=0,
                   ground_box_high=False, player_height=None):
    """Factory function to create random obstacle types"""
    # Determine which obstacle types are available based on time
    available_types = ['ground_box']
    if seconds_survived >= 30:
        available_types.append('mange')
    if seconds_survived >= 10:
        available_types.append('fabiano')
    if seconds_survived >= 20:
        available_types.append('bruce')
    obstacle_type = random.choice(available_types)
    
    if obstacle_type == 'bruce':
        # Bruce spawns at ground level
        bruce_img = pygame.image.load(os.path.join(assets_path, 'Bruce.png')).convert_alpha()
        scale_factor = 0.216
        new_width = int(bruce_img.get_width() * scale_factor)
        new_height = int(bruce_img.get_height() * scale_factor)
        bruce_img = pygame.transform.scale(bruce_img, (new_width, new_height))
        y = ground_height
        return Obstacle(x, y, new_width, new_height, bruce_img, 'bruce')
    
    elif obstacle_type == 'fabiano':
        # Fabiano spawns in the air (between ground and mid-screen)
        fabiano_img = pygame.image.load(os.path.join(assets_path, 'Fabiano.png')).convert_alpha()
        scale_factor = 0.1944
        new_width = int(fabiano_img.get_width() * scale_factor)
        new_height = int(fabiano_img.get_height() * scale_factor)
        fabiano_img = pygame.transform.scale(fabiano_img, (new_width, new_height))
        # Random height between 20% and 50% of screen height (in the air)
        min_y = int(screen_height * 0.2)
        max_y = int(screen_height * 0.5)
        y = random.randint(min_y, max_y)
        return Obstacle(x, y, new_width, new_height, fabiano_img, 'fabiano')

    elif obstacle_type == 'mange':
        # Mange sweeps vertically across a wide range
        mange_img = pygame.image.load(os.path.join(assets_path, 'mange.png')).convert_alpha()
        scale_factor = 0.168  # 30% smaller than previous size
        new_width = int(mange_img.get_width() * scale_factor)
        new_height = int(mange_img.get_height() * scale_factor)
        mange_img = pygame.transform.scale(mange_img, (new_width, new_height))
        top = int(screen_height * 0.15)
        bottom = min(screen_height - new_height - 5, int(ground_height + new_height * 0.4))
        bottom = max(bottom, top + 20)
        return BouncingObstacle(x, mange_img, top, bottom, angular_speed=3)
    
    else:
        # Ground box (original obstacle)
        box_height = 60  # Twice the previous height
        y = ground_height  # Align top with player ground position
        return Obstacle(x, y, 60, box_height, None)


def start_background_music(assets_path):
    """Start looping background music if not already playing"""
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        if not pygame.mixer.music.get_busy():
            music_path = os.path.join(assets_path, 'Take_Me_Home_(Alcolympics Anthem).mp3')
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(0.7)
            pygame.mixer.music.play(-1)
    except Exception as e:
        print(f"Could not load background music: {e}")


class SipAndSprintGame:
    """Main game class for Sip and Sprint side-scroller"""
    
    def __init__(self, player_name, all_players):
        pygame.init()
        
        # Get fullscreen resolution
        info = pygame.display.Info()
        screen_width = info.current_w
        screen_height = info.current_h
        
        self.screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Sip and Sprint - {player_name}")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 48)
        
        # Store screen dimensions
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Adjust ground height based on screen height and optional offset
        self.ground_height = int(screen_height * 0.78) + PLAYER_GROUND_OFFSET
        
        # Game objects
        self.player = Player(100, self.ground_height)
        self.background = Background(screen_width, screen_height)
        self.obstacles = []
        
        # Game state
        self.score = 0
        self.time_survived = 0  # in frames
        self.game_over = False
        self.retry_game = False
        self.player_name = player_name
        self.all_players = all_players
        self.other_players = [p for p in all_players if p != player_name]
        self.selected_victim = None
        self.selected_next_player = None
        self.next_box_high = False  # Alternate ground box height at start
        
        # Spawn first obstacles
        self.obstacle_spawn_timer = 0
        self.obstacle_spawn_delay = 100
        
        # Cache static text renders to avoid re-rendering every frame
        self.cached_player_text = self.small_font.render(f"Player: {self.player_name}", True, BLACK)
        self.cached_instructions = self.small_font.render("Hold SPACE: Charge Jump | ESC: Quit", True, BLACK)
        self.cached_time_text = None
        self.cached_klunks_text = None
        self.last_time = -1
        self.last_klunks = -1
        
        # Ensure music is playing (started in splash screen)
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        start_background_music(assets_path)
        
    def spawn_obstacle(self):
        """Spawn a new obstacle"""
        import os
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        obstacle = create_obstacle(
            self.screen_width,
            self.screen_width,
            self.screen_height,
            self.ground_height,
            assets_path,
            self.get_seconds_survived(),
            ground_box_high=self.next_box_high,
            player_height=self.player.height,
        )
        self.obstacles.append(obstacle)
        if obstacle.obstacle_type == 'ground_box':
            self.next_box_high = not self.next_box_high
    
    def handle_events(self):
        """Handle player input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_over = True
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.player.start_jump_charge()
                elif event.key == pygame.K_ESCAPE:
                    self.game_over = True
                    return False
                elif event.key == pygame.K_RETURN and self.game_over:
                    return False
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.player.release_jump()
        
        # Handle charging jump while space is held
        if not self.game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                self.player.charge_jump()
        
        return True
    
    def update(self):
        """Update game state"""
        if self.game_over:
            return
        
        # Get current scroll speed (increases every 100 seconds)
        current_scroll_speed = self.get_current_scroll_speed()
        
        # Update player
        self.player.update()
        
        # Update background
        self.background.update(current_scroll_speed)
        
        # Update obstacles
        for obstacle in self.obstacles[:]:
            obstacle.update(current_scroll_speed)
            
            # Check collision
            player_center, player_rx, player_ry, _ = self.player.get_hit_ellipse()
            if obstacle.obstacle_type in ['bruce', 'fabiano', 'mange']:
                # Use ellipse-to-ellipse collision for image-based obstacles
                obstacle_center, obs_rx, obs_ry, _ = obstacle.get_hit_ellipse()
                # Simple ellipse collision: check if distance between centers is within combined radii
                dx = (obstacle_center[0] - player_center[0])
                dy = (obstacle_center[1] - player_center[1])
                # Normalized distance
                dist = ((dx / (player_rx + obs_rx))**2 + (dy / (player_ry + obs_ry))**2)**0.5
                if dist < 1:
                    self.game_over = True
            else:
                # Use ellipse-to-rect collision for ground boxes
                if ellipse_rect_collision(player_center, player_rx, player_ry, obstacle.get_rect()):
                    self.game_over = True
            
            # Remove off-screen obstacles
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)
                self.score += 10
        
        # Spawn new obstacles
        self.obstacle_spawn_timer += 1
        if self.obstacle_spawn_timer >= self.obstacle_spawn_delay:
            self.obstacle_spawn_timer = 0
            self.spawn_obstacle()
            # Gradually increase difficulty
            if self.obstacle_spawn_delay > 50:
                self.obstacle_spawn_delay -= 0.5
        
        # Update time survived (1 frame = 1/60 second, we'll count it as meters)
        self.time_survived += 1
    
    def get_current_scroll_speed(self):
        """Calculate scroll speed based on time survived (increases every 10 seconds)"""
        base_speed = SCROLL_SPEED
        time_intervals = int(self.get_seconds_survived() / 10)
        # Increase speed by 1 pixel per frame for each 20 seconds
        return base_speed + time_intervals
    
    def get_seconds_survived(self):
        """Convert frames to seconds (1 meter = 1 second)"""
        return self.time_survived / FPS
    
    def get_klunks_to_give(self):
        """Calculate klunks to give based on time (1 klunk per 10 seconds)"""
        return int(self.get_seconds_survived() / 10)
    
    def draw(self):
        """Draw everything"""
        # Draw background
        self.background.draw(self.screen)
        
        # Draw obstacles
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        
        # Draw player
        self.player.draw(self.screen)
        
        # Draw UI - cache text renders to improve performance
        seconds = int(self.get_seconds_survived())
        klunks = self.get_klunks_to_give()
        
        # Only re-render text when values change
        if seconds != self.last_time:
            self.cached_time_text = self.font.render(f"Time: {seconds}s", True, BLACK)
            self.last_time = seconds
        
        if klunks != self.last_klunks:
            self.cached_klunks_text = self.small_font.render(f"Klunks to give: {klunks}", True, BLACK)
            self.last_klunks = klunks
        
        # Blit cached surfaces
        if self.cached_time_text:
            self.screen.blit(self.cached_time_text, (10, 10))
        if self.cached_klunks_text:
            self.screen.blit(self.cached_klunks_text, (10, 50))
        self.screen.blit(self.cached_player_text, (10, 80))
        self.screen.blit(self.cached_instructions, (self.screen_width - 350, 10))
        
        # Game over screen with player selection
        if self.game_over:
            overlay = pygame.Surface((self.screen_width, self.screen_height))
            overlay.set_alpha(200)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))
            
            game_over_text = self.large_font.render("GAME OVER!", True, WHITE)
            self.screen.blit(game_over_text, (self.screen_width // 2 - 150, 50))
            
            final_time = self.font.render(f"Time Survived: {int(self.get_seconds_survived())} seconds", True, WHITE)
            self.screen.blit(final_time, (self.screen_width // 2 - 180, 120))
            
            klunks = self.get_klunks_to_give()
            button_y = 260
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()[0]

            # Section: give klunks
            if klunks > 0 and self.other_players:
                klunks_text = self.font.render(f"You have {klunks} klunk{'s' if klunks > 1 else ''} to give!", True, (255, 255, 100))
                self.screen.blit(klunks_text, (self.screen_width // 2 - 180, 170))
                select_text = self.small_font.render("Click on a player to give them the drinks:", True, WHITE)
                self.screen.blit(select_text, (self.screen_width // 2 - 180, 220))

                for i, player in enumerate(self.other_players):
                    button_rect = pygame.Rect(self.screen_width // 2 - 150, button_y + i * 50, 300, 40)
                    is_hovering = button_rect.collidepoint(mouse_pos)
                    if mouse_pressed and is_hovering:
                        self.selected_victim = player
                    color = BUTTON_HOVER if is_hovering else BUTTON_COLOR
                    if self.selected_victim == player:
                        color = (50, 200, 50)
                    pygame.draw.rect(self.screen, color, button_rect)
                    pygame.draw.rect(self.screen, WHITE, button_rect, 2)
                    player_btn_text = self.small_font.render(player, True, WHITE)
                    text_rect = player_btn_text.get_rect(center=button_rect.center)
                    self.screen.blit(player_btn_text, text_rect)
            else:
                no_klunks_text = self.font.render("No klunks to give this time!", True, WHITE)
                self.screen.blit(no_klunks_text, (self.screen_width // 2 - 180, 200))
                self.selected_victim = "nobody"  # Allow continuing without selection

            # Section: choose next player
            next_player_title_y = button_y + len(self.other_players) * 50 + 30
            next_title = self.small_font.render("Select next player (or press ENTER to finish):", True, WHITE)
            self.screen.blit(next_title, (self.screen_width // 2 - 200, next_player_title_y))

            next_button_start_y = next_player_title_y + 30
            for i, player in enumerate(self.all_players):
                button_rect = pygame.Rect(self.screen_width // 2 - 150, next_button_start_y + i * 50, 300, 40)
                is_hovering = button_rect.collidepoint(mouse_pos)
                if mouse_pressed and is_hovering:
                    self.selected_next_player = player
                color = BUTTON_HOVER if is_hovering else BUTTON_COLOR
                if self.selected_next_player == player:
                    color = (50, 200, 50)
                pygame.draw.rect(self.screen, color, button_rect)
                pygame.draw.rect(self.screen, WHITE, button_rect, 2)
                player_btn_text = self.small_font.render(player, True, WHITE)
                text_rect = player_btn_text.get_rect(center=button_rect.center)
                self.screen.blit(player_btn_text, text_rect)

            continue_text = self.small_font.render("Press ENTER after selections", True, (100, 255, 100))
            self.screen.blit(continue_text, (self.screen_width // 2 - 150, next_button_start_y + len(self.all_players) * 50 + 10))
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        return int(self.get_seconds_survived()), self.get_klunks_to_give(), self.selected_victim, self.selected_next_player


def show_splash_screen():
    """Display splash screen and wait for any key press"""
    pygame.init()
    info = pygame.display.Info()
    screen_width = info.current_w
    screen_height = info.current_h
    screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
    pygame.display.set_caption("Sip n' Sprint")
    clock = pygame.time.Clock()
    
    # Load splash image and start music
    assets_path = os.path.join(os.path.dirname(__file__), 'assets')
    start_background_music(assets_path)
    splash_image = pygame.image.load(os.path.join(assets_path, 'Splashscreen.png')).convert()
    # Scale splash to fill screen while maintaining aspect ratio
    splash_rect = splash_image.get_rect()
    scale_factor = max(screen_width / splash_rect.width, screen_height / splash_rect.height)
    new_width = int(splash_rect.width * scale_factor)
    new_height = int(splash_rect.height * scale_factor)
    splash_image = pygame.transform.scale(splash_image, (new_width, new_height))
    # Center the image
    x_offset = (screen_width - new_width) // 2
    y_offset = (screen_height - new_height) // 2
    
    # Display splash screen
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                else:
                    waiting = False
        
        screen.fill(BLACK)
        screen.blit(splash_image, (x_offset, y_offset))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    # Keep mixer alive; just close the splash display
    pygame.display.quit()


def get_player_names():
    """Display pygame window to enter player names"""
    pygame.init()
    info = pygame.display.Info()
    screen_width = info.current_w
    screen_height = info.current_h
    screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
    pygame.display.set_caption("Sip n' Sprint - Enter Players")
    clock = pygame.time.Clock()
    
    # Load splash background with transparency
    import os
    assets_path = os.path.join(os.path.dirname(__file__), 'assets')
    splash_bg = pygame.image.load(os.path.join(assets_path, 'Splashscreen.png')).convert()
    # Scale to fill screen
    splash_rect = splash_bg.get_rect()
    scale_factor = max(screen_width / splash_rect.width, screen_height / splash_rect.height)
    new_width = int(splash_rect.width * scale_factor)
    new_height = int(splash_rect.height * scale_factor)
    splash_bg = pygame.transform.scale(splash_bg, (new_width, new_height))
    # Set 50% opacity
    splash_bg.set_alpha(128)
    # Center
    x_offset = (screen_width - new_width) // 2
    y_offset = (screen_height - new_height) // 2
    
    font = pygame.font.Font(None, 48)
    small_font = pygame.font.Font(None, 32)
    
    # State
    current_input = ""
    players = []
    active = True
    
    while active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_RETURN:
                    # Add current player and start if we have at least one
                    if current_input.strip():
                        players.append(current_input.strip())
                        current_input = ""
                    if players:
                        active = False
                elif event.key == pygame.K_BACKSPACE:
                    current_input = current_input[:-1]
                elif event.key == pygame.K_COMMA or event.key == pygame.K_TAB:
                    # Add current player to list
                    if current_input.strip():
                        players.append(current_input.strip())
                        current_input = ""
                else:
                    # Add character to input (limit length)
                    if len(current_input) < 20 and event.unicode.isprintable():
                        current_input += event.unicode
        
        # Draw
        screen.fill(BLACK)
        screen.blit(splash_bg, (x_offset, y_offset))
        
        # Title
        title = font.render("Enter Player Names", True, WHITE)
        title_rect = title.get_rect(center=(screen_width // 2, 100))
        screen.blit(title, title_rect)
        
        # Instructions
        inst1 = small_font.render("Type name and press COMMA or TAB to add player", True, WHITE)
        inst1_rect = inst1.get_rect(center=(screen_width // 2, 160))
        screen.blit(inst1, inst1_rect)
        
        inst2 = small_font.render("Press ENTER to start game | ESC to exit", True, WHITE)
        inst2_rect = inst2.get_rect(center=(screen_width // 2, 200))
        screen.blit(inst2, inst2_rect)
        
        # Current input box
        input_box_y = 280
        pygame.draw.rect(screen, WHITE, (screen_width // 2 - 300, input_box_y, 600, 60), 2)
        
        input_text = font.render(current_input + "|", True, WHITE)
        input_rect = input_text.get_rect(center=(screen_width // 2, input_box_y + 30))
        screen.blit(input_text, input_rect)
        
        # Player list
        list_y = 380
        list_title = small_font.render("Players:", True, (100, 255, 100))
        screen.blit(list_title, (screen_width // 2 - 300, list_y))
        
        for i, player in enumerate(players):
            player_text = small_font.render(f"{i+1}. {player}", True, WHITE)
            screen.blit(player_text, (screen_width // 2 - 300, list_y + 40 + i * 35))
        
        # Start button hint
        if players:
            start_hint = small_font.render("Press ENTER to start!", True, (100, 255, 100))
            start_rect = start_hint.get_rect(center=(screen_width // 2, screen_height - 100))
            screen.blit(start_hint, start_rect)
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.display.quit()
    return players


def start_game(gamesession: GameSession):
    """Entry point for the Alcolympics framework"""
    # Show splash screen first
    show_splash_screen()
    
    # Use players provided by the framework
    players = gamesession.players
    if not players:
        print("No players provided. Exiting game.")
        return {}
    for player in players:
        if player not in gamesession.stats:
            gamesession.stats[player] = GameStats()

    # Initialize stats accumulator
    game_stats_dict = {p: GameStats() for p in players}

    current_player = players[0]
    while True:
        game = SipAndSprintGame(current_player, players)
        time_survived, klunks_to_give, victim, next_player = game.run()

        # Update stats for the player who played
        game_stats_dict[current_player].games_played += 1
        game_stats_dict[current_player].klunkar_givna += klunks_to_give
        if time_survived >= 100:
            game_stats_dict[current_player].Ws += 1
        else:
            game_stats_dict[current_player].Ls += 1

        # Give klunks to the selected victim
        if victim and victim != "nobody" and klunks_to_give > 0:
            game_stats_dict[victim].klunkar_druckna += klunks_to_give

        # Decide next player
        if next_player and next_player in players:
            current_player = next_player
        else:
            break

    return game_stats_dict


if __name__ == "__main__":
    # For testing the game standalone
    gamesession = GameSession()
    gamesession.players = ["Alice", "Bob", "Charlie"]
    for player in gamesession.players:
        gamesession.stats[player] = GameStats()
    
    result = start_game(gamesession)
    
    print("\nGame Stats:")
    for player, stats in result.items():
        if stats.games_played > 0 or stats.klunkar_druckna > 0 or stats.klunkar_givna > 0:
            print(f"\n{player}:")
            print(f"  Klunks Drunk: {stats.klunkar_druckna}")
            print(f"  Klunks Given: {stats.klunkar_givna}")
            print(f"  Games Played: {stats.games_played}")
            print(f"  Wins: {stats.Ws}")
            print(f"  Losses: {stats.Ls}")
