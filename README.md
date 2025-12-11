# Welcome to Alcolympics! 🍻🏅

To proceed, you **MUST** follow the sacred rules of the game:

1. **Work on your own branch**

2. **DO NOT TOUCH main.py**

3. 🎉 **Have Fun**

4. 🔁 **Follow Rule 1, 2 & 3**



## 🎮 How to play
install all necessary dependencies
* ```python3 install_all_requirements.py```

Go crazy! 
* ```python3 main.py```



## 💡 Got an idea of a game? Contribute! (shurda)

`main.py` contains the game’s main loop, a terminal-based menu that serves as the hub and dynamically adds all games placed in the `games` folder.

You can build your game with any GUI or language you like, but it **MUST** be wrapped in a Python file so it can be integrated with the main loop.

Create a new folder inside `games/` with your game's full name — this name will be displayed in the main menu.  
Your main file **MUST** be named **`start.py`** and **MUST** include a **`start_game()`** function, which will be called by the main loop to run your game.

You can use the `GameSession` class provided by `./utility/state_classes.py` to access all relevant game session data for your game.

Don’t forget to add the dependencies needed for your game in a requirements.txt file.

### See tutorial.md for detailed instructions on creating a game.
