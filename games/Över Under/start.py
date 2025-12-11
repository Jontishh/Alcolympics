from utility.state_classes import GameSession, GameStats


import os
import pygame
import random

def start_game(gamesession: GameSession):
    """Main game function - implements the full Över/Under pygame game"""
    pygame.init()
    
    # Set SDL_VIDEO_CENTERED to ensure window appears on main monitor
    os.environ['SDL_VIDEO_CENTERED'] = '1'
    screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
    
    deck = get_deck()
    game_stats = {}
    
    # Initialize player stats
    for player in gamesession.players:
        game_stats[player] = GameStats()
        game_stats[player].games_played = 1
    
    current_player_index = 0
    rounds = 2  # Number of rounds per player

    current_card = deck.pop()
    
    for round_num in range(rounds):
        for player_idx, player in enumerate(gamesession.players):
            if len(deck) < 1:
                deck = get_deck()  # Reshuffle if deck is low
            
            # Show current card and get player's guess
            guess = show_card_and_get_guess(screen, current_card, player, round_num + 1)
            if guess is None:  # Player quit
                return game_stats
            
            # Draw next card
            next_card = deck.pop()
            
            # Determine if guess was correct
            current_value = card_numeric_value(current_card.value)
            next_value = card_numeric_value(next_card.value)
            
            correct = False
            if guess == 'over' and next_value > current_value:
                correct = True
            elif guess == 'under' and next_value < current_value:
                correct = True
            elif guess == 'same' and next_value == current_value:
                correct = True
            
            # Show result
            quit = show_result(screen, current_card, next_card, guess, correct, player)
            if quit:  # Player quit
                return game_stats
            
            # Update stats
            if correct:
                game_stats[player].Ws += 1
            else:
                game_stats[player].Ls += 1
                game_stats[player].klunkar_druckna += 1  # Drink on wrong guess
            
            # The next card becomes the current card for the next turn
            current_card = next_card
    
    pygame.quit()
    return game_stats

def show_card_and_get_guess(screen, current_card, player_name, round_num):
    """Show the current card and ask player for their guess"""
    width, height = screen.get_size()
    pygame.display.set_caption(f"Över/Under - {player_name} Round {round_num}")
    
    # Colors
    bg_color = (20, 30, 40)  # Dark blue background
    card_bg_color = (255, 255, 255)
    text_color = (255, 255, 255)
    
    # Fonts - scale with screen size
    title_font = pygame.font.SysFont('arial', int(height * 0.08), bold=True)
    font = pygame.font.SysFont('arial', int(height * 0.04))
    button_font = pygame.font.SysFont('arial', int(height * 0.045), bold=True)
    
    clock = pygame.time.Clock()
    running = True
    choice = None
    
    # Button dimensions and positions - scale with screen
    button_w, button_h = int(width * 0.15), int(height * 0.08)
    button_y = height - int(height * 0.15)
    over_rect = pygame.Rect(width//2 - button_w*1.5 - 20, button_y, button_w, button_h)
    under_rect = pygame.Rect(width//2 - button_w//2, button_y, button_w, button_h)
    same_rect = pygame.Rect(width//2 + button_w//2 + 20, button_y, button_w, button_h)
    
    # Load card image
    card_img = load_card_image(current_card)
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                return None
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if over_rect.collidepoint(mx, my):
                    choice = 'over'
                    running = False
                elif under_rect.collidepoint(mx, my):
                    choice = 'under'
                    running = False
                elif same_rect.collidepoint(mx, my):
                    choice = 'same'
                    running = False
        
        screen.fill(bg_color)
        
        # Card dimensions and position - center on screen with proper playing card ratio (5:7)
        card_height = int(height * 0.4)
        card_width = int(card_height * 5 / 7)  # Standard playing card ratio
        card_x, card_y = width//2 - card_width//2, int(height * 0.1) + 300
        
        # Draw card shadow for depth
        shadow_offset = 8
        pygame.draw.rect(screen, (0, 0, 0, 100), 
                        (card_x + shadow_offset, card_y + shadow_offset, card_width, card_height), 
                        border_radius=16)
        
        # Draw card background
        pygame.draw.rect(screen, card_bg_color, (card_x, card_y, card_width, card_height), border_radius=16)
        pygame.draw.rect(screen, (200, 200, 200), (card_x, card_y, card_width, card_height), width=1, border_radius=16)
        
        # Draw card image or fallback
        if card_img:
            # Add consistent white border padding (smaller)
            border_padding = 8
            available_width = card_width - (2 * border_padding)
            available_height = card_height - (2 * border_padding)
            
            # Stretch card image to exactly fill the 5:7 ratio area
            scaled_img = pygame.transform.smoothscale(card_img, (available_width, available_height))
            img_x = card_x + border_padding
            img_y = card_y + border_padding
            screen.blit(scaled_img, (img_x, img_y))
        else:
            # Fallback text - large and centered
            card_font = pygame.font.SysFont('arial', int(card_height * 0.3), bold=True)
            text = card_font.render(str(current_card.value), True, (0, 0, 0))
            text_x = card_x + (card_width - text.get_width()) // 2
            text_y = card_y + (card_height - text.get_height()) // 2 - int(card_height * 0.1)
            screen.blit(text, (text_x, text_y))
            
            suit_text = font.render(str(current_card.suit), True, (200, 0, 0))
            suit_x = card_x + (card_width - suit_text.get_width()) // 2
            suit_y = text_y + text.get_height() + 10
            screen.blit(suit_text, (suit_x, suit_y))
        
        # Draw fancy buttons with gradients and hover effects
        button_colors = [(50, 200, 50), (200, 50, 50), (50, 50, 200)]  # Green, Red, Blue
        button_texts = ["ÖVER", "UNDER", "SAMMA"]
        button_rects = [over_rect, under_rect, same_rect]
        
        for i, (rect, color, text) in enumerate(zip(button_rects, button_colors, button_texts)):
            # Button shadow
            pygame.draw.rect(screen, (0, 0, 0, 50), 
                           (rect.x + 4, rect.y + 4, rect.width, rect.height), 
                           border_radius=12)
            
            # Button background with gradient effect
            pygame.draw.rect(screen, color, rect, border_radius=12)
            pygame.draw.rect(screen, tuple(min(255, c + 30) for c in color), 
                           (rect.x, rect.y, rect.width, rect.height//2), border_radius=12)
            
            # Button border
            pygame.draw.rect(screen, (255, 255, 255), rect, width=3, border_radius=12)
            
            # Button text - centered
            text_surface = button_font.render(text, True, (255, 255, 255))
            text_x = rect.x + (rect.width - text_surface.get_width()) // 2
            text_y = rect.y + (rect.height - text_surface.get_height()) // 2
            screen.blit(text_surface, (text_x, text_y))
        
        # Title and instructions - positioned lower
        title_text = title_font.render(f"{player_name} - Omgång {round_num}", True, text_color)
        screen.blit(title_text, (width//2 - title_text.get_width()//2, int(height * 0.1)))
        
        instr_text = font.render("Är nästa kort ÖVER, UNDER eller SAMMA som detta?", True, text_color)
        screen.blit(instr_text, (width//2 - instr_text.get_width()//2, int(height * 0.1)+150))
        
        # Exit instruction
        exit_text = pygame.font.SysFont('arial', int(height * 0.025)).render("Tryck ESC för att avsluta", True, (150, 150, 150))
        screen.blit(exit_text, (20, height - 40))
        
        pygame.display.flip()
        clock.tick(30)
    
    return choice

def show_result(screen, current_card, next_card, guess, correct, player_name):
    """Show the result of the guess with improved styling matching the choice screen"""
    width, height = screen.get_size()
    pygame.display.set_caption(f"Resultat - {player_name}")
    
    # Colors matching the choice screen
    bg_color = (20, 30, 40)  # Dark blue background
    card_bg_color = (255, 255, 255)
    text_color = (255, 255, 255)
    
    # Fonts - scale with screen size
    title_font = pygame.font.SysFont('arial', int(height * 0.08), bold=True)
    font = pygame.font.SysFont('arial', int(height * 0.04))
    button_font = pygame.font.SysFont('arial', int(height * 0.045), bold=True)
    result_font = pygame.font.SysFont('arial', int(height * 0.06), bold=True)
    
    clock = pygame.time.Clock()
    
    # Load card images
    current_img = load_card_image(current_card)
    next_img = load_card_image(next_card)
    
    # Card dimensions with proper ratio (same as choice screen)
    card_height = int(height * 0.35)
    card_width = int(card_height * 5 / 7)  # Standard playing card ratio
    
    # Position cards side by side
    card_spacing = int(width * 0.1)
    card1_x = width//2 - card_width - card_spacing//2
    card2_x = width//2 + card_spacing//2
    card_y = height//2 - card_height//2
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key in [pygame.K_SPACE, pygame.K_RETURN]) or event.type == pygame.MOUSEBUTTONDOWN:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return True  # Indicate quit
        
        screen.fill(bg_color)
        
        # Draw current card (left)
        # Card shadow
        shadow_offset = 8
        pygame.draw.rect(screen, (0, 0, 0, 100), 
                        (card1_x + shadow_offset, card_y + shadow_offset, card_width, card_height), 
                        border_radius=16)
        # Card background
        pygame.draw.rect(screen, card_bg_color, (card1_x, card_y, card_width, card_height), border_radius=16)
        pygame.draw.rect(screen, (200, 200, 200), (card1_x, card_y, card_width, card_height), width=1, border_radius=16)
        
        # Draw current card image
        if current_img:
            # Add consistent white border padding (matching choice screen)
            border_padding = 8
            available_width = card_width - (2 * border_padding)
            available_height = card_height - (2 * border_padding)
            
            # Stretch card image to exactly fill the 5:7 ratio area
            scaled_img = pygame.transform.smoothscale(current_img, (available_width, available_height))
            img_x = card1_x + border_padding
            img_y = card_y + border_padding
            screen.blit(scaled_img, (img_x, img_y))
        
        # Draw next card (right)
        # Card shadow
        pygame.draw.rect(screen, (0, 0, 0, 100), 
                        (card2_x + shadow_offset, card_y + shadow_offset, card_width, card_height), 
                        border_radius=16)
        # Card background
        pygame.draw.rect(screen, card_bg_color, (card2_x, card_y, card_width, card_height), border_radius=16)
        pygame.draw.rect(screen, (200, 200, 200), (card2_x, card_y, card_width, card_height), width=1, border_radius=16)
        
        # Draw next card image
        if next_img:
            # Add consistent white border padding (matching choice screen)
            border_padding = 8
            available_width = card_width - (2 * border_padding)
            available_height = card_height - (2 * border_padding)
            
            # Stretch card image to exactly fill the 5:7 ratio area
            scaled_img = pygame.transform.smoothscale(next_img, (available_width, available_height))
            img_x = card2_x + border_padding
            img_y = card_y + border_padding
            screen.blit(scaled_img, (img_x, img_y))
        
        # Card labels
        current_label = font.render("FÖREGÅENDE KORT", True, (200, 200, 200))
        screen.blit(current_label, (card1_x + card_width//2 - current_label.get_width()//2, card_y - 90))
        
        next_label = font.render("NÄSTA KORT", True, (200, 200, 200))
        screen.blit(next_label, (card2_x + card_width//2 - next_label.get_width()//2, card_y - 90))
        
        # Title
        title_text = title_font.render(f"{player_name} - Resultat", True, text_color)
        screen.blit(title_text, (width//2 - title_text.get_width()//2, int(height * 0.05)))
        
        # Your guess - translate to Swedish
        guess_swedish = {"over": "ÖVER", "under": "UNDER", "same": "SAMMA"}.get(guess, guess.upper())
        guess_text = font.render(f"Du gissade: {guess_swedish}", True, (200, 200, 200))
        screen.blit(guess_text, (width//2 - guess_text.get_width()//2, int(height * 0.15)))
        
        # Result - big and prominent
        result_text = "RÄTT!" if correct else "FEL!"
        result_color = (50, 255, 50) if correct else (255, 50, 50)
        result_surface = result_font.render(result_text, True, result_color)
        screen.blit(result_surface, (width//2 - result_surface.get_width()//2, card_y + card_height + 60))
        
        # Drink instruction if wrong
        if not correct:
            drink_text = button_font.render(f"{player_name} TA EN KLUNK!", True, (255, 150, 150))
            screen.blit(drink_text, (width//2 - drink_text.get_width()//2, card_y + card_height + 160))
        
        # Continue instruction
        continue_text = font.render("Tryck SPACE eller ENTER för att fortsätta", True, (150, 150, 150))
        screen.blit(continue_text, (width//2 - continue_text.get_width()//2, height - 80))
        
        # ESC instruction
        exit_text = pygame.font.SysFont('arial', int(height * 0.025)).render("Tryck ESC för att avsluta", True, (150, 150, 150))
        screen.blit(exit_text, (20, height - 40))
        
        pygame.display.flip()
        clock.tick(30)

def load_card_image(card):
    """Load the card image, return None if not found"""
    value_map = {'A': 'ace', 'J': 'jack', 'Q': 'queen', 'K': 'king'}
    folder = os.path.join(os.path.dirname(__file__), 'playing_cards')
    v = value_map.get(card.value.upper(), card.value.lower())
    s = card.suit.lower()
    filename = f"{v}_of_{s}.png"
    card_image_path = os.path.join(folder, filename)
    
    if os.path.exists(card_image_path):
        return pygame.image.load(card_image_path)
    return None


class PlayingCard:
    def __init__(self, value, suit):
        self.value = value
        self.suit = suit

    def __repr__(self):
        return f"{self.value} of {self.suit}"

    def show_card(self):
        """
        Display a card using pygame, loading the correct image from the playing_cards folder.
        card_value: e.g. 'A', '2', ..., '10', 'J', 'Q', 'K', 'joker'
        card_suit: e.g. 'spades', 'hearts', 'diamonds', 'clubs', or None for jokers
        """
        pygame.init()
        width, height = 300, 450
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Show Card")
        bg_color = (34, 34, 34)
        card_color = (255, 255, 255)
        running = True
        clock = pygame.time.Clock()

        # Map value/suit to filename
        value_map = {'A': 'ace', 'J': 'jack', 'Q': 'queen', 'K': 'king', 'joker': 'joker'}
        suit_map = {'spades': 'spades', 'hearts': 'hearts', 'diamonds': 'diamonds', 'clubs': 'clubs'}
        folder = os.path.join(os.path.dirname(__file__), 'playing_cards')
        if self.value and self.suit:
            v = value_map.get(self.value.upper(), self.value.lower())
            s = suit_map.get(self.suit.lower(), self.suit.lower())
            filename = f"{v}_of_{s}.png"
        elif self.value and self.value.lower() == 'joker':
            filename = 'red_joker.png'  # or 'black_joker.png' (choose as needed)
        else:
            filename = None
        card_image_path = os.path.join(folder, filename) if filename else None

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key in [pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN]):
                    running = False
            screen.fill(bg_color)
            pygame.draw.rect(screen, card_color, (50, 50, 200, 350), border_radius=16)
            if card_image_path and os.path.exists(card_image_path):
                card_img = pygame.image.load(card_image_path)
                card_img = pygame.transform.smoothscale(card_img, (180, 330))
                screen.blit(card_img, (60, 60))
            else:
                # fallback to text
                font = pygame.font.SysFont('arial', 72)
                small_font = pygame.font.SysFont('arial', 36)
                text = font.render(str(self.value), True, (0, 0, 0))
                screen.blit(text, (width//2 - text.get_width()//2, height//2 - text.get_height()//2 - 30))
                if self.suit:
                    suit_text = small_font.render(str(self.suit), True, (200, 0, 0))
                    screen.blit(suit_text, (width//2 - suit_text.get_width()//2, height//2 + 40))
            pygame.display.flip()
            clock.tick(30)
        pygame.quit()

def get_deck():
    """Return a shuffled deck as a list of (value, suit) tuples."""
    deck = [PlayingCard(value, suit) for value in (['A'] + [str(n) for n in range(2, 11)] + ['J', 'Q', 'K']) for suit in ['spades', 'hearts', 'diamonds', 'clubs']]
    random.shuffle(deck)
    return deck

def card_numeric_value(card_value):
    if card_value == 'A':
        return 1
    if card_value == 'J':
        return 11
    if card_value == 'Q':
        return 12
    if card_value == 'K':
        return 13
    return int(card_value)

def ask_over_under_same(current_card):
    """
    Show the current card and ask the player to choose over, under, or same for the next card.
    Returns: 'over', 'under', or 'same'
    """
    pygame.init()
    width, height = 400, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Över/Under - Make your guess!")
    bg_color = (34, 34, 34)
    card_color = (255, 255, 255)
    font = pygame.font.SysFont('arial', 32)
    button_font = pygame.font.SysFont('arial', 28)
    clock = pygame.time.Clock()
    running = True
    choice = None
    # Button rects
    button_w, button_h = 120, 50
    over_rect = pygame.Rect(40, 500, button_w, button_h)
    under_rect = pygame.Rect(160, 500, button_w, button_h)
    same_rect = pygame.Rect(280, 500, button_w, button_h)
    # Card image
    value, suit = current_card
    value_map = {'A': 'ace', 'J': 'jack', 'Q': 'queen', 'K': 'king'}
    suit_map = {'spades': 'spades', 'hearts': 'hearts', 'diamonds': 'diamonds', 'clubs': 'clubs'}
    folder = os.path.join(os.path.dirname(__file__), 'playing_cards')
    v = value_map.get(value.upper(), value.lower())
    s = suit_map.get(suit.lower(), suit.lower())
    filename = f"{v}_of_{s}.png"
    card_image_path = os.path.join(folder, filename)
    card_img = None
    if os.path.exists(card_image_path):
        card_img = pygame.image.load(card_image_path)
        card_img = pygame.transform.smoothscale(card_img, (180, 330))
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if over_rect.collidepoint(mx, my):
                    choice = 'over'
                    running = False
                elif under_rect.collidepoint(mx, my):
                    choice = 'under'
                    running = False
                elif same_rect.collidepoint(mx, my):
                    choice = 'same'
                    running = False
        screen.fill(bg_color)
        pygame.draw.rect(screen, card_color, (110, 80, 180, 330), border_radius=16)
        if card_img:
            screen.blit(card_img, (120, 90))
        else:
            card_font = pygame.font.SysFont('arial', 72)
            text = card_font.render(str(value), True, (0, 0, 0))
            screen.blit(text, (width//2 - text.get_width()//2, 200))
            suit_text = font.render(str(suit), True, (200, 0, 0))
            screen.blit(suit_text, (width//2 - suit_text.get_width()//2, 300))
        # Draw buttons
        pygame.draw.rect(screen, (0, 200, 0), over_rect, border_radius=10)
        pygame.draw.rect(screen, (200, 0, 0), under_rect, border_radius=10)
        pygame.draw.rect(screen, (0, 0, 200), same_rect, border_radius=10)
        screen.blit(button_font.render("Över", True, (255,255,255)), (over_rect.x+20, over_rect.y+10))
        screen.blit(button_font.render("Under", True, (255,255,255)), (under_rect.x+10, under_rect.y+10))
        screen.blit(button_font.render("Samma", True, (255,255,255)), (same_rect.x+15, same_rect.y+10))
        # Instructions
        instr = font.render("Är nästa kort över, under eller samma?", True, (255,255,255))
        screen.blit(instr, (width//2 - instr.get_width()//2, 30))
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
    return choice

# Example usage for standalone test
if __name__ == "__main__":
    start_game(GameSession())