import time
from rich.console import Console, Group
from rich.panel import Panel
from rich.align import Align
from rich.prompt import Prompt
from rich.table import Table
from rich.text import Text
from rich.prompt import Confirm

from utility.smart_game_discovery import discover_games
from utility.state_classes import GameStats

def fancy_welcome(console: Console):
    # Larger Olympic rings ASCII art with better spacing
    olympic_rings = Text(style="bold")
    
    # Add extra vertical spacing
    olympic_rings.append("\n\n")
    
    # Line 1
    olympic_rings.append("    .,::OOO::,.", "bright_blue")
    olympic_rings.append("     .,ooOOOoo,.", "black")
    olympic_rings.append("     .,::OOO::,.\n", "bright_red")

    
    # Line 2
    olympic_rings.append("    .:'         `:.", "bright_blue")
    olympic_rings.append(" .8'         `8. ", "black")
    olympic_rings.append(".:'         `:.\n", "bright_red")
    
    # Line 3
    olympic_rings.append("    :\"           \":", "bright_blue")
    olympic_rings.append(" 8\"           \"8 ", "black")
    olympic_rings.append(":\"           \":\n", "bright_red")
    
    # Line 4 (interlocking part)
    olympic_rings.append("    :,        ", "bright_blue")
    olympic_rings.append(".,:", "yellow")
    olympic_rings.append("::", "bright_blue")
    olympic_rings.append("\"\"::,.", "yellow")
    olympic_rings.append("     .,:", "green")
    olympic_rings.append("o8", "black")
    olympic_rings.append("OO::,.", "green")
    olympic_rings.append("        ,:\n", "bright_red")
    
    # Line 5 (interlocking part)
    olympic_rings.append("     :,,    ", "bright_blue")
    olympic_rings.append(".:'", "yellow")
    olympic_rings.append(" ,:", "bright_blue")
    olympic_rings.append("   8o ", "black")
    olympic_rings.append("`:. ", "yellow")
    olympic_rings.append(".:'", "green")
    olympic_rings.append(" o8   ", "black")
    olympic_rings.append(":, ", "bright_red")
    olympic_rings.append("`:.", "green")
    olympic_rings.append("    ,,:\n", "bright_red")
    
    # Line 6 (interlocking part)
    olympic_rings.append("     `^OOoo", "bright_blue")
    olympic_rings.append(":\"", "yellow")
    olympic_rings.append("O^'     ", "bright_blue")
    olympic_rings.append("`^88oo", "black")
    olympic_rings.append(":\"", "green")
    olympic_rings.append("8^'", "black")
    olympic_rings.append("     `^O\":ooOO^'\n", "bright_red")
    
    # Line 7
    olympic_rings.append("    :,           ,:", "yellow")
    olympic_rings.append(" :,", "green")
    olympic_rings.append("           ,:\n", "green")
    
    # Line 8
    olympic_rings.append("    :,,       ,,:", "yellow")
    olympic_rings.append("   :,,", "green")
    olympic_rings.append("       ,,:\n", "green")
    
    # Line 9
    olympic_rings.append("    `^Oo,,,oO^'     ", "yellow")
    olympic_rings.append("`^OOoooOO^'\n", "green")
    
    # Add extra spacing after rings
    olympic_rings.append("\n\n")
    
    # Larger drink emojis with more spacing
    drinks_art = "    🍺      🍷      🍸      🍻    "
    
    # Larger title with ASCII art
    title_art = """
╔═════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                     ║
║     █████╗ ██╗      ██████╗ ██████╗ ██╗  ██╗   ██╗██████╗  ███╗   ███╗██████╗ ██╗ ██████╗███████╗   ║
║    ██╔══██╗██║     ██╔════╝██╔═══██╗██║  ╚██╗ ██╔╝██╔══██╗ ████╗ ████║██╔══██╗██║██╔════╝██╔════╝   ║
║    ███████║██║     ██║     ██║   ██║██║   ╚████╔╝ ██████╔╝ ██╔████╔██║██████╔╝██║██║     ███████╗   ║
║    ██╔══██║██║     ██║     ██║   ██║██║    ╚██╔╝  ██╔═══╝  ██║╚██╔╝██║██╔═══╝ ██║██║     ╚════██║   ║
║    ██║  ██║███████╗╚██████╗╚██████╔╝███████╗██║   ██║      ██║ ╚═╝ ██║██║     ██║╚██████╗███████║   ║
║    ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝      ╚═╝     ╚═╝╚═╝     ╚═╝ ╚═════╝╚══════╝   ║
║                                                                                                     ║
╚═════════════════════════════════════════════════════════════════════════════════════════════════════╝
"""
    
    term_width = console.size.width
    term_height = console.size.height
    
    # Create the panel with larger padding
    panel = Panel(
        Align.center(
            olympic_rings + Text.from_markup(f"\n[center]{drinks_art}[/center]\n") + 
            Text.from_markup(f"[bold deep_pink2]{title_art}[/bold deep_pink2]"),
            vertical="middle"
        ),
        title="🥇🥇🥇 [bold hot_pink3]ALCOLYMPICS[/bold hot_pink3] 🥇🥇🥇",
        subtitle="[bold]by Alcohol Enjoyers[/bold]",
        border_style="hot_pink3",
        padding=(3, 15),
        width=term_width,
        height=term_height-1,
        style="on grey11"
    )
    
    console.clear()
    console.print(panel, justify="center")

    input()

def print_main_menu(console: Console):
    console.clear()
    
    # Larger menu with better spacing
    menu_text = """
    
    ╔════════════════════════════════════════════╗
    ║                                            ║
    ║           [bold cyan]1.[/bold cyan]  START PLAYING                ║
    ║                                            ║
    ║           [bold cyan]2.[/bold cyan]  VIEW LEADERBOARD             ║
    ║                                            ║
    ║           [bold cyan]3.[/bold cyan]  SHOW ALLTIME GOAT 🐐         ║
    ║                                            ║
    ║           [bold cyan]4.[/bold cyan]  EXIT                         ║
    ║                                            ║
    ╚════════════════════════════════════════════╝
    
    """
    
    menu_panel = Panel(
        Align.center(
            menu_text,
            vertical="middle"
        ),
        title="[bold hot_pink3]═══ MAIN MENU ═══[/bold hot_pink3]",
        border_style="hot_pink3",
        width=70,
        height=22,
        padding=(2, 5),
        style="on grey11"
    )
    console.print("\n\n")
    console.print(menu_panel, justify="center")
    console.print("\n")

def print_start_playing(console: Console):
    console.clear()
    console.print("\n\n\n")
    
    # Show initial message
    console.print(Panel(
        Align.center(
            "\n\n[bold hot_pink3]🎮 GAME STARTING SOON! 🎮[/bold hot_pink3]\n\n"
            "[bold]Get ready for the ultimate drinking game experience![/bold]\n\n",
            vertical="middle"
        ), 
        border_style="hot_pink3",
        width=80,
        height=12,
        padding=(2, 5),
        style="on grey11"
    ), justify="center")
    
    time.sleep(3)
    
    # Progress bar animation
    console.print("\n")
    loading_chars = ["🍺", "🍷", "🍸", "🍻", "🥃", "🍶"]
    for i in range(21):  # 0 to 20 for percentage
        progress = "█" * i + "░" * (20 - i)
        char = loading_chars[i % len(loading_chars)]
        percentage = i * 5
        console.clear()
        loading_text = f"[bold hot_pink3]{char} Loading... {percentage}% [{progress}][/bold hot_pink3]"
        console.print(loading_text, justify="center", end="")
        time.sleep(0.15)
    
    console.print("\n\n")
    
    # Final message
    final_panel = Panel(
        Align.center(
            "\n[bold hot_pink3]🎉 Ready to play! 🎉[/bold hot_pink3]\n\n",
            vertical="middle"
        ),
        border_style="hot_pink3",
        width=50,
        height=8,
        padding=(1, 3),
        style="on grey11"
    )
    console.clear()
    console.print(final_panel, justify="center")
    
    time.sleep(2)

def get_ascii_art_text(text):
    """Converts text to ASCII art representation using a block font"""
    chars = {
        ' ': ["  ", "  ", "  ", "  ", "  ", "  "],
        'A': [" █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
        'B': ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██████╔╝", "╚═════╝ "],
        'C': [" ██████╗", "██╔════╝", "██║     ", "██║     ", "╚██████╗", " ╚═════╝"],
        'D': ["██████╗ ", "██╔══██╗", "██║  ██║", "██║  ██║", "██████╔╝", "╚═════╝ "],
        'E': ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗", "╚══════╝"],
        'F': ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "██║     ", "╚═╝     "],
        'G': [" ██████╗ ", "██╔════╝ ", "██║  ███╗", "██║   ██║", "╚██████╔╝", " ╚═════╝ "],
        'H': ["██║  ██║", "██║  ██║", "███████║", "██║  ██║", "██║  ██║", "╚═╝  ╚═╝"],
        'I': ["██╗", "██║", "██║", "██║", "██║", "╚═╝"],
        'J': ["     ██╗", "     ██║", "     ██║", "██   ██║", "╚█████╔╝", " ╚════╝ "],
        'K': ["██╗  ██╗", "██║ ██╔╝", "█████╔╝ ", "██╔═██╗ ", "██║  ██╗", "╚═╝  ╚═╝"],
        'L': ["██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"],
        'M': ["███╗   ███╗", "████╗ ████║", "██╔████╔██║", "██║╚██╔╝██║", "██║ ╚═╝ ██║", "╚═╝     ╚═╝"],
        'N': ["███╗  ██╗", "████╗ ██║", "██╔██╗██║", "██║╚████║", "██║ ╚███║", "╚═╝  ╚══╝"],
        'O': [" ██████╗ ", "██╔═══██╗", "██║   ██║", "██║   ██║", "╚██████╔╝", " ╚═════╝ "],
        'P': ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔═══╝ ", "██║     ", "╚═╝     "],
        'Q': [" ██████╗ ", "██╔═══██╗", "██║   ██║", "██║   ██║", "╚██████╔╝", " ╚════██ "],
        'R': ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
        'S': ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
        'T': ["████████╗", "╚══██╔══╝", "   ██║   ", "   ██║   ", "   ██║   ", "   ╚═╝   "],
        'U': ["██╗  ██╗", "██║  ██║", "██║  ██║", "██║  ██║", "╚█████╔╝", " ╚════╝ "],
        'V': ["██╗   ██╗", "██║   ██║", "██║   ██║", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚═══╝  "],
        'W': ["██╗    ██╗", "██║    ██║", "██║ █╗ ██║", "██║███╗██║", "╚███╔███╔╝", " ╚══╝╚══╝ "],
        'X': ["██╗  ██╗", "╚██╗██╔╝", " ╚███╔╝ ", " ██╔██╗ ", "██╔╝ ██╗", "╚═╝  ╚═╝"],
        'Y': ["██╗   ██╗", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚██╔╝  ", "   ██║   ", "   ╚═╝   "],
        'Z': ["███████╗", "╚══███╔╝", "  ███╔╝ ", " ███╔╝  ", "███████╗", "╚══════╝"],
        'Å': ["   █╗   ", " █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "╚═╝  ╚═╝"],
        'Ä': ["██╗  ██╗", " █████╔╝", "██╔══██╗", "███████║", "██╔══██║", "╚═╝  ╚═╝"],
        'Ö': ["██╗   ██╗", " ██████╔╝", "██╔═══██╗", "██║   ██║", "╚██████╔╝", " ╚═════╝ "],
        '1': [" ██╗", "███║", "╚██║", " ██║", " ██║", " ╚═╝"],
        '2': ["██████╗ ", "╚════██╗", " █████╔╝", "██╔═══╝ ", "███████╗", "╚══════╝"],
        '3': ["██████╗ ", "╚════██╗", " █████╔╝", " ╚═══██╗", "██████╔╝", "╚═════╝ "],
        '4': ["██╗  ██╗", "██║  ██║", "███████║", "╚════██║", "     ██║", "     ╚═╝"],
        '5': ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
        '6': [" ██████╗ ", "██╔════╝ ", "███████╗ ", "██╔═══██╗", "╚██████╔╝", " ╚═════╝ "],
        '7': ["████████╗", "╚════██╔╝", "    ██╔╝ ", "   ██╔╝  ", "  ██╔╝   ", "  ╚═╝    "],
        '8': [" ██████╗ ", "██╔═══██╗", "╚██████╔╝", "██╔═══██╗", "╚██████╔╝", " ╚═════╝ "],
        '9': [" ██████╗ ", "██╔═══██╗", "╚███████║", " ╚════██║", " ██████╔╝", " ╚═════╝ "],
        '0': [" ██████╗ ", "██╔═████╗", "██║██╔██║", "████╔╝██║", "╚██████╔╝", " ╚═════╝ "],
        '?': ["██████╗ ", "╚════██╗", " █████╔╝", " ╚═══╝  ", "  ██╗   ", "  ╚═╝   "],
        '!': ["██╗", "██║", "██║", "╚═╝", "██╗", "╚═╝"],
        '-': ["      ", "      ", "█████╗", "╚════╝", "      ", "      "]
    }
    
    text = text.upper()
    lines = ["", "", "", "", "", ""]
    
    for idx, char in enumerate(text):
        if char in chars:
            char_lines = chars[char]
            for i in range(6):
                lines[i] += char_lines[i]
                if idx < len(text) - 1:
                    lines[i] += " "
        else:
            # Fallback for unknown chars
            for i in range(6):
                lines[i] += "   "
                if idx < len(text) - 1:
                    lines[i] += " "
                
    return "\n".join(lines)

def show_alltime_goat(console: Console, db):
    """Display the all-time GOAT - player who drank the most on a single date"""
    console.clear()
    
    try:
        # Get all entries from database
        all_entries = db.all_entries()
        if not all_entries:
            console.print(Panel(
                Align.center(
                    "\n[bold red]❌ NO PLAYERS FOUND ❌[/bold red]\n\n"
                    "[bold]No players have been recorded yet![/bold]\n"
                    "[dim]Play some games first to find the GOAT![/dim]\n",
                    vertical="middle"
                ),
                border_style="red",
                width=70,
                height=10,
                padding=(2, 5),
                style="on grey11"
            ), justify="center")
            
            console.print("\n[bold hot_pink3]>>> Press Enter to return to main menu...[/bold hot_pink3]")
            input()
            return
        
        # Find the player with most drinks (taken + given) on a single date
        candidates = []
        max_score = 0
        
        for entry in all_entries:
            drinks_taken = entry.get('klunkar_druckna', 0)
            drinks_given = entry.get('klunkar_givna', 0)
            total_score = drinks_taken + drinks_given
            
            if total_score > max_score:
                max_score = total_score
                candidates = [entry]
            elif total_score == max_score and max_score > 0:
                candidates.append(entry)
        
        goat_player = None
        goat_score = 0
        goat_drinks_taken = 0
        goat_drinks_given = 0
        goat_date = None
        tie_message = ""
        
        if candidates:
            # Sort candidates to find the winner
            # Primary tie-breaker: Most drinks taken
            # Secondary tie-breaker: Most recent date
            candidates.sort(key=lambda x: (x.get('klunkar_druckna', 0), x.get('date', '')), reverse=True)
            
            winner = candidates[0]
            goat_player = winner.get('name', 'Unknown')
            goat_score = max_score
            goat_drinks_taken = winner.get('klunkar_druckna', 0)
            goat_drinks_given = winner.get('klunkar_givna', 0)
            goat_date = winner.get('date', 'Unknown')
            
            if len(candidates) > 1:
                runner_up = candidates[1]
                if winner.get('klunkar_druckna', 0) > runner_up.get('klunkar_druckna', 0):
                    tie_message = "Tie broken by most drinks taken!"
                elif winner.get('date', '') > runner_up.get('date', ''):
                    tie_message = "Tie broken by most recent date!"
                else:
                    tie_message = "Tie broken by alphabetical order!"
        
        if not goat_player or goat_score == 0:
            console.print(Panel(
                Align.center(
                    "\n[bold yellow]🤔 NO GOAT FOUND YET 🤔[/bold yellow]\n\n"
                    "[bold]No one has taken any drinks yet![/bold]\n"
                    "[dim]Play some games and make mistakes to crown a GOAT![/dim]\n",
                    vertical="middle"
                ),
                border_style="yellow",
                width=70,
                height=10,
                padding=(2, 5),
                style="on grey11"
            ), justify="center")
            
            console.print("\n[bold hot_pink3]>>> Press Enter to return to main menu...[/bold hot_pink3]")
            input()
            return
        
        # Create the epic GOAT display
        goat_emojis = "🐐 🐐 🐐 🐐 🐐 🐐 🐐 🐐 🐐 🐐 🐐 🐐"
        goat_art = """
████████╗██╗  ██╗███████╗    ██████╗  ██████╗  █████╗ ████████╗
╚══██╔══╝██║  ██║██╔════╝   ██╔════╝ ██╔═══██╗██╔══██╗╚══██╔══╝
 ██║   ███████║█████╗     ██║  ███╗██║   ██║███████║   ██║   
 ██║   ██╔══██║██╔══╝     ██║   ██║██║   ██║██╔══██║   ██║   
 ██║   ██║  ██║███████╗   ╚██████╔╝╚██████╔╝██║  ██║   ██║   
 ╚═╝   ╚═╝  ╚═╝╚══════╝    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝   ╚═╝   
"""
        
        # Generate ASCII art for the player name with smart wrapping/fallback
        term_width = console.size.width
        panel_width = min(120, term_width - 4)
        max_content_width = panel_width - 10  # Safety margin for padding/borders
        
        player_ascii = get_ascii_art_text(goat_player)
        ascii_width = max(len(line) for line in player_ascii.split('\n'))
        
        if ascii_width <= max_content_width:
            player_display = Align.center(Text(player_ascii, style="bold gold1", justify="left"))
        else:
            # Try wrapping by words
            words = goat_player.split()
            wrapped_ascii_parts = []
            current_line = []
            possible = True
            
            for word in words:
                # Check if single word fits
                word_ascii = get_ascii_art_text(word)
                if max(len(line) for line in word_ascii.split('\n')) > max_content_width:
                    possible = False
                    break
                
                # Check if adding to current line fits
                test_line = " ".join(current_line + [word])
                test_ascii = get_ascii_art_text(test_line)
                if max(len(line) for line in test_ascii.split('\n')) <= max_content_width:
                    current_line.append(word)
                else:
                    if current_line:
                        wrapped_ascii_parts.append(get_ascii_art_text(" ".join(current_line)))
                    current_line = [word]
            
            if current_line:
                wrapped_ascii_parts.append(get_ascii_art_text(" ".join(current_line)))
            
            if possible and wrapped_ascii_parts:
                full_wrapped_ascii = "\n".join(wrapped_ascii_parts)
                player_display = Align.center(Text(full_wrapped_ascii, style="bold gold1", justify="left"))
            else:
                # Fallback to normal text if wrapping fails or words are too long
                player_display = Text(goat_player.upper(), style="bold gold1", justify="center")
        
        # Create content group using Group for better layout control
        content_group = Group(
            Align.center(Text(goat_emojis, style="none", justify="center")),
            Text("\n"),
            Align.center(Text(goat_art, style="none", no_wrap=True, overflow="crop", justify="center")),
            Text("\n"),
            Align.center(Text(goat_emojis, style="none", justify="center")),
            Text("\n"),
            Text("🏆 GREATEST OF ALL TIME 🏆", style="bold gold1", justify="center"),
            Text("\n"),
            Text("🔥 LEGENDARY PERFORMANCE 🔥", style="bold bright_red", justify="center"),
            Text("\n"),
            Text("CHAMPION:", style="bold bright_white", justify="center"),
            player_display,
            Text("\n"),
            Text.from_markup(f"[bold bright_white]TOTAL SCORE:[/bold bright_white] [bold bright_red]{goat_score}[/bold bright_red]", justify="center"),
            Text("\n"),
            Text.from_markup(f"[bold bright_white]DRINKS TAKEN:[/bold bright_white] [bold cyan]{goat_drinks_taken} 🍺[/bold cyan]", justify="center"),
            Text.from_markup(f"[bold bright_white]DRINKS GIVEN:[/bold bright_white] [bold green]{goat_drinks_given} 🎁[/bold green]", justify="center"),
            Text("\n"),
            Text.from_markup(f"[bold bright_white]DATE OF GLORY:[/bold bright_white] [bold bright_cyan]{goat_date}[/bold bright_cyan]", justify="center"),
            Text("\n"),
            Text(tie_message, style="bold orange1", justify="center"),
            Text("\n"),
            Text("🌟 This player showed the ultimate dedication to the game! 🌟", style="bold yellow", justify="center"),
            Text("💪 A true legend who went above and beyond! 💪", style="bold magenta", justify="center"),
            Text("\n"),
            Text("\"With great drinks comes great responsibility\" - GOAT Proverb", style="italic dim", justify="center"),
            Text("\n"),
            Text("🐐 🍺 🏆 ALL HAIL THE GOAT! 🏆 🍺 🐐", style="bold", justify="center")
        )
        
        # Display in a magnificent panel
        goat_panel = Panel(
            content_group,
            title="[bold gold1 on red] 🐐 THE GOAT 🐐 [/bold gold1 on red]",
            border_style="gold1",
            width=panel_width,
            padding=(1, 2),
            style="on black"
        )
        
        console.print("\n")
        console.print(goat_panel, justify="center")
        
    except Exception as e:
        console.print(f"[bold red]Error retrieving GOAT data: {e}[/bold red]")
    
    console.print("\n\n[bold hot_pink3]>>> Press any key to return to main menu...[/bold hot_pink3]")
    input()

def view_leaderboard(console: Console, db):
    console.clear()
    console.print("\n\n")
    
    # Larger leaderboard table with better spacing
    table = Table(
        title="\n🏆 LEADERBOARD 🏆\n", 
        show_header=True, 
        header_style="bold hot_pink3",
        box=None,  # Remove box for cleaner look
        padding=(1, 3),  # Add padding between columns
        width=120
    )
    
    table.add_column("RANK", style="bold yellow", justify="center", width=10)
    table.add_column("PLAYER", style="bold white", justify="center", width=20)
    table.add_column("WINS", style="bold hot_pink3", justify="center", width=10)
    table.add_column("GAMES PLAYED", style="bold", justify="center", width=15)
    table.add_column("DRINKS TAKEN", style="bold cyan", justify="center", width=20)
    table.add_column("DRINKS GIVEN", style="bold green", justify="center", width=20)
    table.add_column("DATE", style="bold magenta", justify="center", width=20)
    try:
        # Get all entries from database (each entry is already a session)
        all_entries = db.all_entries()
        all_sessions = []
        
        # Convert database entries to session format
        for entry in all_entries:
            session_data = {
                'player': entry.get('name', 'Unknown'),
                'date': entry.get('date', 'Unknown'),
                'wins': entry.get('Ws', 0),
                'games_played': entry.get('games_played', 0),
                'drinks_taken': entry.get('klunkar_druckna', 0),
                'drinks_given': entry.get('klunkar_givna', 0)
            }
            all_sessions.append(session_data)
        
        # Sort by wins (descending), then by games played (descending) as tiebreaker
        all_sessions.sort(key=lambda x: (x['wins'], x['games_played']), reverse=True)
        
        # Create leaderboard entries (limit to top 15 sessions)
        leaderboard = []
        medals = ["🥇", "🥈", "🥉"]
        
        for i, session in enumerate(all_sessions[:15]):
            rank_display = f"{medals[i]} {i+1}" if i < 3 else f"  {i+1}"
            leaderboard.append((
                rank_display,
                session['player'],
                str(session['wins']),
                str(session['games_played']),
                str(session['drinks_taken']),
                str(session['drinks_given']),
                session['date']
            ))
    
    except Exception as e:
        # Fallback to placeholder data if database is empty or has issues
        leaderboard = [
            ("🥇 1st", "Alice", "42", "7", "15", "5", "2023-10-01"),
            ("🥈 2nd", "Bob", "37", "6", "12", "4", "2023-09-28"),
            ("🥉 3rd", "Charlie", "29", "5", "10", "3", "2023-09-25"),
            ("  4th", "David", "24", "4", "8", "2", "2023-09-20"),
            ("  5th", "Eve", "18", "3", "6", "1", "2023-09-15"),
        ]
    
    if not leaderboard:
        leaderboard = [("--", "No players yet!", "0", "0", "0", "0", "-")]
    for rank, name, wins, games, drinks_taken, drinks_given, date in leaderboard:
        table.add_row(rank, name, wins, games, drinks_taken, drinks_given, date)
    
    # Center the table in a panel
    leaderboard_panel = Panel(
        Align.center(table),
        border_style="hot_pink3",
        padding=(2, 5),
        width=130,
        style="on grey11"
    )
    
    console.print(leaderboard_panel, justify="center")
    console.print("\n\n[bold hot_pink3]>>> Press Enter to return to the main menu...[/bold hot_pink3]")
    input()

def add_players(console: Console, game_session, db):
    """Add players to the current game session"""
    console.clear()
    
    console.print(Panel(
        Align.center(
            "\n[bold hot_pink3]🎮 ADD PLAYERS 🎮[/bold hot_pink3]\n\n"
            "[bold]Enter player names for this game session[/bold]\n",
            vertical="middle"
        ),
        border_style="hot_pink3",
        width=70,
        height=10,
        padding=(2, 5),
        style="on grey11"
    ), justify="center")
    
    game_session.players = []
    while True:
        if game_session.players:
            player_list = ", ".join(game_session.players)
            console.print(f"\n[bold hot_pink3]Current players:[/bold hot_pink3] {player_list}")
        
        name = Prompt.ask("\n[bold hot_pink3]Enter player name (or 'done' to finish)[/bold hot_pink3]", show_choices=False)
        
        if name.lower() == 'done':
            if len(game_session.players) < 1:
                console.print("[bold red]You need at least 1 player to start![/bold red]")
                continue
            break
        
        if name and name not in game_session.players:
            game_session.players.append(name)
            # Add player to database if they don't exist today
            if (db.add_player(name)):
                console.print(f"[green]✓ Added {name}[/green]")
                game_session.stats[name] = GameStats()
            else:
                console.print(f"[yellow]⚠ {name} already exists in today's database, continuing on same stats[/yellow]")
                game_session.stats[name] = GameStats()
                # If player exists, load their stats from DB
                existing = db.get_player(name)
                if existing:
                    game_session.stats[name].klunkar_druckna = existing.get("klunkar_druckna", 0)
                    game_session.stats[name].klunkar_givna = existing.get("klunkar_givna", 0)
                    game_session.stats[name].Ws = existing.get("Ws", 0)
                    game_session.stats[name].Ls = existing.get("Ls", 0)
                    game_session.stats[name].games_played = existing.get("games_played", 0)
        elif name in game_session.players:
            console.print("[red]Player already added![/red]")
    
    console.print(f"\n[bold green]✓ {len(game_session.players)} players ready to play![/bold green]")
    time.sleep(2)


def game_selection_menu(console: Console, game_session, db):
    """Display available games menu with dynamically discovered games"""
    console.clear()
    
    # Discover available games
    available_games = discover_games()
    
    if not available_games:
        console.print(Panel(
            Align.center(
                "\n[bold red]❌ NO GAMES FOUND ❌[/bold red]\n\n"
                "[bold]No games were found in the games folder![/bold]\n"
                "[dim]Make sure games are properly installed in subfolders with start.py files[/dim]\n",
                vertical="middle"
            ),
            border_style="red",
            width=70,
            height=12,
            padding=(2, 5),
            style="on grey11"
        ), justify="center")
        
        input("\n[bold hot_pink3]Press Enter to return to main menu...[/bold hot_pink3]")
        return True
    
    # Build dynamic menu
    menu_text = "\n\n═════════════════════════════════════════════════════════\n\n"
    for i, game in enumerate(available_games, 1):
        # Format game name (capitalize and replace underscores with spaces)
        display_name = game.replace('_', ' ').title()
        menu_text += f"[bold cyan]{i}.[/bold cyan]  {display_name}\n\n"
    manage_option = len(available_games) + 1
    stats_option = len(available_games) + 2
    back_option = len(available_games) + 3
    menu_text += "\n\n════════════════════════════════════════════\n\n"
    menu_text += f"[bold cyan]{manage_option}.[/bold cyan]  MANAGE PLAYERS\n\n"
    menu_text += f"[bold cyan]{stats_option}.[/bold cyan]  VIEW CURRENT STATS\n\n"
    menu_text += f"[bold cyan]{back_option}.[/bold cyan]  BACK TO MAIN MENU\n\n"
    menu_text += "═════════════════════════════════════════════════════════\n\n"
    
    games_panel = Panel(
        Align.center(
            menu_text,
            vertical="middle"
        ),
        title="[bold hot_pink3]═══ SELECT GAME ═══[/bold hot_pink3]",
        border_style="hot_pink3",
        width=80,
        height=30 + len(available_games) * 2,
        padding=(2, 5),
        style="on grey11"
    )
    
    # Show current players
    if game_session.players:
        player_list = ", ".join(game_session.players)
        console.print(f"\n[bold hot_pink3]Players:[/bold hot_pink3] {player_list}\n")
    
    console.print(games_panel, justify="center")
    
    # Create valid choices list
    valid_choices = [str(i) for i in range(1, len(available_games) + 4)]
    
    while True:
        choice = Prompt.ask(f"[bold hot_pink3]>>> Select a game (1-{len(available_games) + 3})[/bold hot_pink3]", 
                          choices=valid_choices, show_choices=False)
        choice_num = int(choice)
        
        if choice_num <= len(available_games):
            # Start the selected game
            selected_game = available_games[choice_num - 1]
            console.clear()
            console.print(f"\n[bold hot_pink3]🎮 Starting {selected_game.replace('_', ' ').title()}... 🎮[/bold hot_pink3]\n")
            time.sleep(1)
            return selected_game
        elif choice_num == manage_option:
            return "manage_players"
        elif choice_num == stats_option:
            return "view_stats"
        else:
            return "main_menu"
        
def view_current_game_stats(console: Console, game_session):
    """Display current game session stats for all players"""
    console.clear()
    console.print("\n\n")
    
    if not game_session.players:
        console.print(Panel(
            Align.center(
                "\n[bold red]❌ NO PLAYERS IN CURRENT SESSION ❌[/bold red]\n\n"
                "[bold]Add players first to view their current game stats![/bold]\n",
                vertical="middle"
            ),
            border_style="red",
            width=70,
            height=8,
            padding=(2, 5),
            style="on grey11"
        ), justify="center")
        
        console.print("\n[bold hot_pink3]>>> Press Enter to return...[/bold hot_pink3]")
        input()
        return
    
    # Create current session stats table
    table = Table(
        title="\n🎮 CURRENT SESSION STATS 🎮\n", 
        show_header=True, 
        header_style="bold hot_pink3",
        box=None,
        padding=(1, 3),
        width=100
    )
    
    table.add_column("PLAYER", style="bold white", justify="center", width=25)
    table.add_column("WINS", style="bold green", justify="center", width=15)
    table.add_column("LOSSES", style="bold red", justify="center", width=15)
    table.add_column("GAMES PLAYED", style="bold cyan", justify="center", width=15)
    table.add_column("DRINKS TAKEN", style="bold magenta", justify="center", width=15)
    table.add_column("DRINKS GIVEN", style="bold yellow", justify="center", width=15)
    
    # Add stats for each player in current session
    for player in game_session.players:
        if player in game_session.stats:
            stats = game_session.stats[player]
            table.add_row(
                player,
                str(stats.Ws),
                str(stats.Ls),
                str(stats.games_played),
                str(stats.klunkar_druckna),
                str(stats.klunkar_givna)
            )
        else:
            # Player hasn't played any games yet
            table.add_row(player, "0", "0", "0", "0", "0")
    
    # Show the table in a panel
    stats_panel = Panel(
        Align.center(table),
        border_style="hot_pink3",
        padding=(2, 5),
        width=100,
        style="on grey11"
    )
    
    console.print(stats_panel, justify="center")
    
    # Show session summary
    total_games = sum(game_session.stats.get(p, GameStats()).games_played for p in game_session.players)
    total_drinks = sum(game_session.stats.get(p, GameStats()).klunkar_druckna for p in game_session.players)
    
    summary_text = f"\n[bold]Session Summary:[/bold]\n"
    summary_text += f"Players: [bold cyan]{len(game_session.players)}[/bold cyan] | "
    summary_text += f"Total Games: [bold cyan]{total_games}[/bold cyan] | "
    summary_text += f"Total Drinks: [bold magenta]{total_drinks}[/bold magenta]"
    
    console.print(Align.center(summary_text), style="dim")
    console.print("\n[bold hot_pink3]>>> Press Enter to return...[/bold hot_pink3]")
    input()

def manage_players(console: Console, game_session, db):
    while True:
        console.clear()
        player_list = ", ".join(game_session.players) if game_session.players else "[none]"
        panel = Panel(
            Align.center(
                f"\n[bold hot_pink3]MANAGE PLAYERS[/bold hot_pink3]\n\n"
                f"[bold]Current players:[/bold] {player_list}\n\n"
                "[bold cyan]1.[/bold cyan] Add player\n"
                "[bold cyan]2.[/bold cyan] Remove player\n"
                "[bold cyan]3.[/bold cyan] Restart session (remove all)\n"
                "[bold cyan]4.[/bold cyan] Back to game menu\n",
                vertical="middle"
            ),
            border_style="hot_pink3",
            width=70,
            height=16,
            padding=(2, 5),
            style="on grey11"
        )
        console.print(panel, justify="center")
        choice = Prompt.ask("[bold hot_pink3]>>> Select an option (1-4)[/bold hot_pink3]", choices=["1","2","3","4"], show_choices=False)
        if choice == "1":
            name = Prompt.ask("[bold hot_pink3]Enter new player name[/bold hot_pink3]", show_choices=False)
            if name and name not in game_session.players:
                game_session.players.append(name)
                if db.player_exists(name):
                    console.print(f"[yellow]⚠ {name} already exists in today's database, continuing on same stats[/yellow]")
                    game_session.stats[name] = GameStats()
                    existing = db.get_player(name)
                    if existing:
                        game_session.stats[name].klunkar_druckna = existing.get("klunkar_druckna", 0)
                        game_session.stats[name].klunkar_givna = existing.get("klunkar_givna", 0)
                        game_session.stats[name].Ws = existing.get("Ws", 0)
                        game_session.stats[name].Ls = existing.get("Ls", 0)
                        game_session.stats[name].games_played = existing.get("games_played", 0)
                else:
                    game_session.stats[name] = GameStats()
                    console.print(f"[green]✓ Added {name}[/green]")
                    db.add_player(name)
            else:
                console.print("[red]Player already exists or invalid![/red]")
            time.sleep(2)
        elif choice == "2":
            if not game_session.players:
                console.print("[red]No players to remove![/red]")
                time.sleep(1)
                continue
            name = Prompt.ask("[bold hot_pink3]Enter player name to remove[/bold hot_pink3]", choices=game_session.players)
            if name in game_session.players:
                game_session.players.remove(name)
                console.print(f"[yellow]Removed {name}[/yellow]")
                time.sleep(1)
        elif choice == "3":
            confirm = Confirm.ask("[bold red]Are you sure you want to restart the session? This will remove all players![/bold red]")
            if confirm:
                game_session.players = []
                console.print("[red]Session restarted. All players removed.[/red]")
                time.sleep(1)
                add_players(console, game_session, db)
                break
        elif choice == "4":
            if not game_session.players:
                console.print("[red]You must have at least one player to continue![/red]")
                time.sleep(1)
                continue
            break
