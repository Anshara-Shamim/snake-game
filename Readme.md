# Snake Game

A Snake game built with Python and Tkinter, featuring a custom pastel theme, sound effects, and a clean UI.

---

## 🎮 Demo

![Snake Game](screenshots/game.PNG)
> *Add a screenshot of your game here*

---

## Features

- **Custom pastel theme** pink snake, golden food, light blue background
- **Snake eyes** eyes move with the snake's head
- **Sound effects** — beep on eating food, different sound on game over
- **Live score tracking** score updates in real time
- **Restart functionality** start button reappears after game over
- **Collision detection** walls and self-collision both end the game

---

## Built With

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| Tkinter | GUI and game canvas |
| Winsound | Sound effects (Windows only) |
| Random | Food spawn positioning |

---

## How to Run

### Requirements
- Python 3.x
- Windows OS (for sound effects via `winsound`)

### Steps
```bash
# Clone the repo
git clone https://github.com/Anshara-Shamim/snake-game.git

# Navigate into the folder
cd snake-game

# Run the game
python snake.py
```

> No external libraries needed — uses Python's built-in modules only!

---

## How to Play

| Key | Action |
|-----|--------|
| ⬆️ Arrow Up | Move Up |
| ⬇️ Arrow Down | Move Down |
| ⬅️ Arrow Left | Move Left |
| ➡️ Arrow Right | Move Right |

- Eat the **golden food** to grow and earn points
- Avoid hitting the **walls** or your own **body**
- Game over shows your final score with a restart option

---

## Game Settings

You can customize the game by editing these constants at the top of `snake.py`:

```python
SPEED = 100        # Lower = faster snake (milliseconds per frame)
SPACE_SIZE = 20    # Size of each grid cell
BODY_PARTS = 3     # Starting length of snake
GAME_WIDTH = 400   # Canvas width
GAME_HEIGHT = 400  # Canvas height
```

---

## Theme Customization

Change the colors by editing these variables:

```python
SNAKE_COLOR = "#FFB6C1"       # Snake body (light pink)
SNAKE_OUTLINE = "#FF69B4"     # Snake border (hot pink)
FOOD_COLOR = "#FFD700"        # Food color (gold)
BACKGROUND_COLOR = "#E6F3FF"  # Background (light blue)
```

---

## Known Limitations

- Sound effects use `winsound` which is **Windows only** on Mac/Linux sounds will be silently skipped or need replacing with `pygame.mixer`
- No high score saving between sessions (future improvement)

---

## What I Learned

- Building a game loop with Tkinter's `after()` method
- Managing game state (score, direction, collision detection)
- Drawing and animating shapes on a canvas
- Handling keyboard input events in a GUI app

---

## Future Improvements

- Add different food types with bonus points
- Save high scores to a file
- Replace `winsound` with `pygame` for cross-platform sound
- Add a dark mode theme
- Add difficulty levels (slow / medium / fast)

---
