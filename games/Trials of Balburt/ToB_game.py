import pygame
import ToB_common as ToB
import random

if ToB.caller != "start.py":
    from utility.state_classes import GameSession, GameStats # type: ignore

game_stats = {}
player_bets = {}
players = []
num_players = -1
__player_colors = {}

bright_colors = [
    (255, 255, 0),    # Yellow
    (255, 0, 0),      # Red
    (0, 128, 255),    # Bright Blue
    (255, 0, 255),    # Pink
    (205, 133, 63),   # Bright Brown (Peru)
    (0, 255, 0),      # Lime
    (255, 165, 0),    # Orange
    (0, 255, 255),    # Cyan
    (128, 0, 255),    # Violet
    (255, 105, 180),  # Hot Pink
    (0, 255, 127),    # Spring Green
    (255, 215, 0),    # Gold
    (0, 191, 255),    # Deep Sky Blue
    (255, 20, 147),   # Deep Pink
    (173, 255, 47),   # Green Yellow
    (0, 255, 200),    # Turquoise
    (255, 69, 0),     # Orange Red
    (124, 252, 0),    # Lawn Green
    (0, 250, 154),    # Medium Spring Green
    (255, 140, 0),    # Dark Orange
    (186, 85, 211),   # Medium Orchid
    (0, 128, 128),    # Teal
    (255, 182, 193),  # Light Pink
    (127, 255, 212),  # Aquamarine
    (240, 230, 140),  # Khaki
    (255, 99, 71),    # Tomato
    (0, 255, 255),    # Aqua
    (255, 0, 127),    # Rose
    (0, 255, 64),     # Bright Green
    (255, 255, 102),  # Light Yellow
]

def init_game(gamesession):
    global game_stats, players, num_players
    game_stats = {}
    if gamesession is None:
        players = ["Alice", "Bob", "Charlie"]
        # players = ["janne","knut","jenny","edvin","anton","erik","gustav","ludvig","olof","adam","felix","albin","jesper","sebastian","nils","hugo","theo","leo","oscar","elliot","william","louis","alexander","olivia","emma","maja","alice","ella","julia","lilly","saga","elsa","freja","agnes","alva","elin","isabelle","tyra"]
    
    elif gamesession is not None:        
        players = gamesession.players        
        
    for player in players:
        if ToB.caller != "start.py":
            game_stats[player] = GameStats() # Initialise gamestats for each player
        else:
            # How do you like them apples?
            class GameStatsClone:
                def __init__(self):
                    self.klunkar_druckna = 0
                    self.klunkar_givna = 0
                    self.Ws = 0
                    self.Ls = 0
                    self.games_played = 0
            
            game_stats[player] = GameStatsClone()
        
        # Give each player a unique bright color
        color = random.choice(bright_colors)        
        __player_colors[player] = color
        if len(bright_colors) > 1:
            bright_colors.remove(color)  # unique colors så långt som möjligt
            
    num_players = len(players)

def render_players():
    # Render players along with their bet, split into multiple rows if needed
    padding = 20
    rect_height = 100
    start_x = 100
    start_y = ToB.DISPLAY_H // 2
    max_width = ToB.DISPLAY_W - start_x * 2

    # Prepare rendered texts and their widths
    rendered = []
    for name in players:
        bet = player_bets.get(name, "")
        bet = ", " + str(bet) if bet != "" else ""
        text_surface = ToB.fonts[1].render(name + bet, True, __player_colors[name])
        text_width, text_height = text_surface.get_size()
        rect_width = text_width + padding * 2
        rendered.append((name, text_surface, rect_width, text_height))

    # Split into rows
    rows = []
    current_row = []
    current_width = 0
    for item in rendered:
        rect_width = item[2]
        if current_row and current_width + rect_width > max_width:
            rows.append(current_row)
            current_row = []
            current_width = 0
        current_row.append(item)
        current_width += rect_width + padding
    if current_row:
        rows.append(current_row)

    # Render each row
    for row_idx, row in enumerate(rows):
        y = start_y + row_idx * (rect_height + padding)
        x = start_x
        for _, text_surface, rect_width, text_height in row:
            pygame.draw.rect(ToB.screen, (50, 50, 50), (x, y, rect_width, rect_height))
            text_x = x + padding
            text_y = y + (rect_height - text_height) // 2
            ToB.screen.blit(text_surface, (text_x, text_y))
            x += rect_width + padding

    
def place_bet(player_name:str, bet:str) -> bool:
    global player_bets
    
    try :
        bet_amount = int(bet)
    except ValueError:
        print("Invalid bet amount, must be an integer.")
        return False
    
    if( bet_amount < 0  or bet_amount > 999):
        return False
    player_bets[player_name] = bet_amount
    return True

__winners = []

def get_winners():
    global game_stats, players, player_bets, __winners
    diffs = {}

    kc = ToB.balburt_killcount
    for player in players:
        diffs[player] = abs(player_bets[player] - kc)
        
    sorted_diffs = sorted(diffs.items(), key=lambda item: item[1])
    __winners = sorted_diffs[:3]

def render_winners():
    global __winners

    assert len(__winners) <= 3, "There should be at most 3 winners to render" 
    
    # Circle properties
    circle_radius = 120
    circle_alpha = 160  # 0-255, lower is more transparent
    colors = [
        (255, 215, 0),    # gold
        (192, 192, 192),  # silver
        (205, 127, 50),   # bronze
    ]

    # Calculate positions based on number of winners
    num = len(__winners)
    if num == 0:
        return  # Nothing to render

    # Spread circles horizontally
    x_positions = [
        int((i + 1) * ToB.DISPLAY_W / (num + 1))
        for i in range(num)
    ]
    if num >= 2:
        x_positions[0], x_positions[1] = x_positions[1], x_positions[0]
        
    y = 2 * ToB.DISPLAY_H // 3

    for i in range(num):
        color = colors[i]
        circle_surf = pygame.Surface((circle_radius*2, circle_radius*2), pygame.SRCALPHA)
        pygame.draw.circle(circle_surf, color + (circle_alpha,), (circle_radius, circle_radius), circle_radius)
        ToB.screen.blit(circle_surf, (x_positions[i] - circle_radius, y - circle_radius))
        
        position = str(i + 1)
        
        # Render position number above the circle
        TS_pos = ToB.fonts[1].render(position, True, color)
        TR_pos = TS_pos.get_rect(center=(x_positions[i], y - circle_radius + 20))
        ToB.screen.blit(TS_pos, TR_pos)
        
        name = __winners[i][0]
        bet = player_bets[__winners[i][0]]

        TS = ToB.fonts[1].render(__winners[i][0] + " (" + str(bet) + ")", True, (255, 255, 255))
        TR = TS.get_rect(center=(x_positions[i], y - 20))
        ToB.screen.blit(TS, TR)
    
def __print_players():
    print("Players:")
    for p in players:
        print(p)

