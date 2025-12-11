# Create Your First Game
In this tutorial you are going to take your first steps towards becoming an Alcolympics game developer and creating a brighter future for all mankind! Strap in, it's gonna be a bumpy ride...

## Setup
- Install python. (duh)
- Clone the alcolympics repo.
- There is probably something else im forgetting

## Step 2 - Beer
Grab a beer or some other refreshing beverage.

## Step 3 - Let's get cracka-ilacking
Open the alcolympics codebase in your favorite code editor and look for the games directory. Here you will create a directory for your new game.

**linux example**
```
cd Alcolympics/games
mkdir 'Tutorial Game'
cd Tutorial\ Game/
pwd
.../Alcolympics/games/Tutorial Game$ 
```

**Other example**   
```
Open the gui and create the new directory in the games directory.
```
As you see, my game is called ```Tutorial Game``` but you can name it whatever you want. 

**Note:** The name of the directory will be name that appears in the game selection menu.

Now that you have your directory, create a python file called ```start.py``` inside your folder. This is the starting point of your game. Your folder should look like this now:
```
games/Tutorial Game$ tree
.
└── start.py

1 directory, 1 file
```

# Step 4 - Let's start for real now
Open the ```start.py``` file, because now we're gonna go crazy!!!  

Copy paste the following lines:
```
try:
    from main import GameSession, GameStats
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
    ... #stub
```
This imports the ```GameSession```, ```GameStats``` and creates the ```start_game()``` function. Now you might be wondering, what the flip is a GameSession, GameStats and what does ```start_game()``` do? Well, let me tell you!

**Note:** on importError it creates a backup ```GameSession``` and ```GameStats```. This is for testing your game, don't worry about it.

**GameSession**:    
The Alcolympics framework uses the ```GameSession``` to inform your game about who the players are and their stats. This is done through two fields in the ```GameSession``` object:
- ```GameSession.players``` A list of all the player names.
- ```GameSession.stats``` A dictionary with (key, value) = (player name, GameStats). 

**GameStats:**  
GameStats is used to keep track of individual player stats, the stats that are tracked are:
- **klunkar_druckna** How many klunks have they drank.
- **klunkar_givna** How many klunks have they given away.
- **Ws** How many games have they taken home the vicroy(dub). 
- **Ls** How many games have they lost. 
- **games_played** How many games have they played.

**Start_game():**   
This function is the entry point to your game. Ya heard! You might have noticed that the function takes the argument ```gamesession```. It's through this you will get access to the gamestats. The return value of ```start_game()``` is a dictionary {playername : GameStats}. 

## Step 5 - Petah, the horse is here
**Note:** This is just an example to show what is possible and how to interact with the ```gamesession``` object and use the .  

In this tutorial we will create the game "drink the beer!" from the famous hit comedy cartoon show Family Guy! For those unfamilliar with the rules it goes something like this:
- You are asked "wanna play drink the beer?"
- Yes/no.
- if yes: Drink the beer.
- if no: Dont drink.   
- Game over.

Let's implement this!

First select a player from the gamesession. 
```
import random

def start_game(gamesession: GameSession):
    selected_player = gamesession.players[random.randint(0, len(gamesession.players)-1)]
```
As you see this is gotten through ```gamesession.players``` because it contains all the current players.

Now we need a gameloop (This is industry jargon in the game devepoler space, it's okay if you don't understand. You don't become a professional game developer in one day :D) 

```

    # game loop
    game = True
    nos = 0
    klunks = 0
    while(game):
        answer = input(f"{selected_player}, wanna play drink the beer? (yes/no): ")
        if answer.lower() == "yes":
            print(f"{selected_player} drinks the beer! 🍺 (drink x klunks)")
            klunks = input(f"how many klunks did you drink: ")
            klunks = int(klunks)
                           
        else:
            nos += 1
            print(f"{selected_player} chose not to drink.")

            if nos >= 2:
                print(f"{selected_player} Gameover")
                game = False
```
This code is the full game. Hopefully you can create a better game...? But we are missing one very important detail, reporting the stats.

## Step 67 - Emergency meeting!!!
You want to tell the alcolympics framework what has transpired during your game. To do this we need to know who drank what, who won, and who lost, and so on, etc, etc.

My game is very simple, the only thing that happend was that one player chooses to drink a number of the klunks. In my game you win if you drink the beer, therefore we want the player to get a W if they drank a beer and an L if they didn't. 

```
    # reporting stats

    game_stats_dict = {}
    for p in gamesession.players:
        game_stats_dict[p] = GameStats()

    
    game_stats_dict[selected_player].klunkar_druckna += klunks
    game_stats_dict[selected_player].games_played += 1
    if klunks > 0:
        game_stats_dict[selected_player].Ws += 1
    else:
        game_stats_dict[selected_player].Ls += 1
    
    return game_stats_dict
```

## Tips 'n' Tricks
You might want to test the game during development. To do this it's easier to run the game standalone instead of running through the Alcolympics framework. The code below allows you to do this, jsut copy paste at the bottom of your start.py file. 

```

if __name__ == "__main__":
    # for testing the game standalone
    players = ["Alice", "Bob", "Charlie"]
    gamesession = GameSession()

    for player in players:
        gamesession.players.append(player)
        gamesession.stats[player] = GameStats()

    res = start_game(gamesession)

    print("Game Stats:")
    for player in res.keys():
        stats = res[player]
        print(f"{player}: Klunks Drunk: {stats.klunkar_druckna}, Games Played: {stats.games_played}, Wins: {stats.Ws}, Losses: {stats.Ls}")
```

## Last Step - Fly my little bird
Now, i've given you the basics. It's time for you to leave the nest, fly out into the big world and make something out of yourself.

And don't forget to bring your beer :) 