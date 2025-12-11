import sys
import time
import os
from rich.console import Console
from rich.prompt import Prompt
from rich.prompt import Confirm

from artifacts.BarkaOlympicsV2 import main as barka_main

from utility.smart_game_discovery import discover_games, start_game
from utility.tui_funcs import fancy_welcome, game_selection_menu, manage_players, print_main_menu, print_start_playing, show_alltime_goat, view_current_game_stats, view_leaderboard, add_players
from utility.state_classes import GameSession

# Import database functions
sys.path.append(os.path.join(os.path.dirname(__file__), 'database'))
import database.db as db

# Initialize Rich console
console = Console()

# Global game session object
game_session = GameSession()

def main_menu():
    while True:
        print_main_menu(console)
        choice = Prompt.ask("[bold hot_pink3]>>> Select an option (1-4)[/bold hot_pink3]", 
                          choices=["1", "2", "3", "4", "-1"], show_choices=False)
        if choice == "1":
            print_start_playing(console)
            if not game_session.players:
                add_players(console, game_session, db)
            # Start main game loop
            main_game_loop()
        elif choice == "2":
            view_leaderboard(console, db)
        elif choice == "3":
            show_alltime_goat(console, db)
        elif choice == "4":
            console.print("\n[bold hot_pink3]Thanks for playing! Goodbye! 🍻[/bold hot_pink3]\n")
            sys.exit()
        elif choice == "-1":
            barka_main()

def main_game_loop():
    """Main game loop"""
    while True:     
        # Game selection menu
        choice_str = game_selection_menu(console, game_session, db)
        
        if choice_str == "view_stats":
            view_current_game_stats(console, game_session)
        elif choice_str == "manage_players":
            manage_players(console, game_session, db)
        elif choice_str == "main_menu":
            # Ask if they want to start a new session or return to main menu
            new_session = Confirm.ask("\n[bold hot_pink3]Start a new game session?[/bold hot_pink3]")
            if new_session:
                game_session.players = []  # Reset players
            break
        else: # Selection is a game
            success = start_game(choice_str, game_session, db, console)
                
            if success:
                console.print(f"\n[bold green]✅ {choice_str.replace('_', ' ').title()} completed successfully![/bold green]")
                console.print("[dim]Player stats have been updated in the database.[/dim]")
            else:
                console.print(f"\n[bold red]❌ Error running {choice_str.replace('_', ' ').title()}[/bold red]")
            
            time.sleep(2)

if __name__ == "__main__":
    fancy_welcome(console)
    main_menu()