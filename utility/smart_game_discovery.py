import sys
import os
import importlib.util
from rich.console import Console

def discover_games():
    """Discover available games in the games folder"""
    games_folder = os.path.join(os.path.dirname(__file__), '../games')
    games = []
    
    if not os.path.exists(games_folder):
        return games
    
    for item in os.listdir(games_folder):
        game_path = os.path.join(games_folder, item)
        if os.path.isdir(game_path):
            start_file = os.path.join(game_path, 'start.py')
            if os.path.exists(start_file):
                games.append(item)
    
    return sorted(games)

def start_game(game_name, game_session, db, console: Console):
    """Start a game by importing and running its start_game function"""
    return_value = True
    try:
        # Path to the game's start.py file
        game_folder = os.path.join(os.path.dirname(__file__), '../games', game_name)
        start_file = os.path.join(game_folder, 'start.py')
        
        # Import the game module
        spec = importlib.util.spec_from_file_location(f"{game_name}_game", start_file)
        game_module = importlib.util.module_from_spec(spec)
        
        # Add the game folder to sys.path temporarily so the game can import other modules
        original_path = sys.path.copy()
        sys.path.insert(0, game_folder)
        
        try:
            spec.loader.exec_module(game_module)
            
            # Call the game's start_game function
            if hasattr(game_module, 'start_game'):
                game_stats = game_module.start_game(game_session)
                
                # Update the database with the game results
                if game_stats:
                    for player, stats in game_stats.items():
                        try:
                            success = db.increment_stats(
                                player,
                                klunkar_druckna=stats.klunkar_druckna,
                                klunkar_givna=stats.klunkar_givna,
                                Ws=stats.Ws,
                                Ls=stats.Ls,
                                games_played=stats.games_played
                            )
                            if success:
                                game_session.stats[player].klunkar_druckna += stats.klunkar_druckna
                                game_session.stats[player].klunkar_givna += stats.klunkar_givna
                                game_session.stats[player].Ws += stats.Ws
                                game_session.stats[player].Ls += stats.Ls
                                game_session.stats[player].games_played += stats.games_played
                            else:
                                console.print(f"[red]Error updating stats for {player}[/red]")
                                return_value = False
                        except Exception as e:
                            console.print(f"[red]Error updating stats for {player}: {e}[/red]")
                            return_value = False
                else:
                    console.print(f"[yellow]⚠ No stats returned from {game_name}[/yellow]")
                    return_value = False
            else:
                console.print(f"[red]Error: {game_name} doesn't have a start_game function[/red]")
                return_value = False
                
        finally:
            # Restore original sys.path
            sys.path = original_path
            
    except Exception as e:
        console.print(f"[red]Error loading game '{game_name}': {e}[/red]")
        return_value = False
    
    return return_value