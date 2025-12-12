# Alcolympics Codebase Guide

## Architecture Overview

Alcolympics is a drinking game framework with a plugin-based architecture. The main loop ([main.py](main.py)) dynamically discovers and loads games from the `games/` folder, manages player sessions, and persists stats to a TinyDB database.

**Core Components:**
- **Main Loop** ([main.py](main.py)): Terminal-based menu hub using Rich library for TUI
- **Game Discovery** ([utility/smart_game_discovery.py](utility/smart_game_discovery.py)): Scans `games/` folder and imports games dynamically
- **State Management** ([utility/state_classes.py](utility/state_classes.py)): `GameSession` and `GameStats` classes
- **Database** ([database/db.py](database/db.py)): TinyDB with per-player, per-date stat tracking

## Critical Rules

🚨 **DO NOT MODIFY [main.py](main.py)** - This is the sacred main loop. Work on your own branch.

## Creating a New Game

1. **Create folder**: `games/Your Game Name/` (folder name appears in menu)
2. **Create entry point**: `start.py` with `start_game(gamesession: GameSession)` function
3. **Return stats**: Dictionary of `{player_name: GameStats}` objects

**Minimal Example:**
```python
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

def start_game(gamesession: GameSession):
    # Access players: gamesession.players (list of names)
    # Access stats: gamesession.stats (dict of {name: GameStats})
    
    # Your game logic here
    
    # Return updated stats for ALL players
    game_stats_dict = {}
    for p in gamesession.players:
        game_stats_dict[p] = GameStats()
    # Update stats as needed
    return game_stats_dict
```

## GameStats Fields

- `klunkar_druckna`: Drinks consumed
- `klunkar_givna`: Drinks given to others
- `Ws`: Wins
- `Ls`: Losses
- `games_played`: Games played (increment by 1)

## Key Patterns

**Game Integration:**
- Games are auto-discovered by folder scanning ([utility/smart_game_discovery.py](utility/smart_game_discovery.py#L10-L22))
- `start_game()` is called with `GameSession` injected
- Stats are automatically persisted to database after game completes
- Games can use any GUI/framework but must be Python-wrappable

**Database:**
- Stats tracked per player, per date (YYYY-MM-DD)
- Use `db.increment_stats()` to update (see [database/db.py](database/db.py#L90-L106))
- Framework handles DB updates automatically after game returns

**Dependencies:**
- Add game-specific dependencies to `games/Your Game Name/requirements.txt`
- Use `pygame-ce` (community edition) for Pygame projects - already installed in this environment
- Run `python3.11 install_all_requirements.py` to install all game dependencies

## Developer Workflows

**Install all dependencies:**
```bash
python3.11 install_all_requirements.py
```

**Run the game:**
```bash
python3.11 main.py
```

**Test a game standalone:**
```bash
python3.11 games/Your\ Game\ Name/start.py
```

**Note:** This project uses Python 3.11. The default `python3` command may point to an older version (3.9).

**Test a game standalone:**
Add this to your `start.py`:
```python
if __name__ == "__main__":
    # Standalone testing setup
    gamesession = GameSession()
    gamesession.players = ["Alice", "Bob"]
    for player in gamesession.players:
        gamesession.stats[player] = GameStats()
    
    result = start_game(gamesession)
    print(result)
```

## Examples

- **Simple text game**: [games/Tutorial Game/start.py](games/Tutorial%20Game/start.py)
- **Pygame side-scroller**: [games/Sip and Sprint/start.py](games/Sip%20and%20Sprint/start.py)
- **Complex game with stages**: [games/Trials of Balburt/](games/Trials%20of%20Balburt/)

See [TUTORIAL.md](TUTORIAL.md) for detailed game creation walkthrough.
