import tkinter as tk
import random
import winsound

# Game settings
GAME_WIDTH = 400
GAME_HEIGHT = 400
SPEED = 100
SPACE_SIZE = 20
BODY_PARTS = 3

# Theme
SNAKE_COLOR = "#FFB6C1"
SNAKE_OUTLINE = "#FF69B4"
SNAKE_EYE_COLOR = "#FFFFFF"
SNAKE_PUPIL_COLOR = "#FFFFFF"
FOOD_COLOR = "#FFD700"
FOOD_HIGHLIGHT = "#FFA500"
BACKGROUND_COLOR = "#E6F3FF"
SCORE_COLOR = "#FF69B4"
BUTTON_COLOR = "#00A2FF"
BUTTON_TEXT_COLOR = "#FFFFFF"

after_id = None


def play_eat_sound():
    winsound.Beep(800, 100)


def play_game_over_sound():
    winsound.Beep(400, 300)


class Snake:
    def __init__(self):
        self.coordinates = []
        self.squares = []
        self.eyes = []

        start_x = GAME_WIDTH // 2
        start_y = GAME_HEIGHT // 2

        for i in range(BODY_PARTS):
            self.coordinates.append([start_x - (i * SPACE_SIZE), start_y])

        for i, (x, y) in enumerate(self.coordinates):
            square = canvas.create_rectangle(
                x + 2, y + 2, x + SPACE_SIZE - 2, y + SPACE_SIZE - 2,
                fill=SNAKE_COLOR, outline=SNAKE_OUTLINE, width=2
            )
            self.squares.append(square)

            if i == 0:
                self.create_eyes(x, y)

    def create_eyes(self, x, y):
        self.eyes = [
            canvas.create_oval(x+5, y+5, x+9, y+9, fill=SNAKE_EYE_COLOR),
            canvas.create_oval(x+11, y+5, x+15, y+9, fill=SNAKE_EYE_COLOR),
            canvas.create_oval(x+6, y+6, x+8, y+8, fill=SNAKE_PUPIL_COLOR),
            canvas.create_oval(x+12, y+6, x+14, y+8, fill=SNAKE_PUPIL_COLOR),
        ]

    def move_eyes(self, x, y):
        for eye in self.eyes:
            canvas.delete(eye)
        self.create_eyes(x, y)


class Food:
    def __init__(self):
        x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
        self.coordinates = [x, y]

        canvas.create_oval(
            x + 2, y + 2, x + SPACE_SIZE - 2, y + SPACE_SIZE - 2,
            fill=FOOD_COLOR, outline=FOOD_HIGHLIGHT, width=2, tag="food"
        )


def next_turn(snake, food):
    global score, after_id

    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))

    square = canvas.create_rectangle(
        x + 2, y + 2, x + SPACE_SIZE - 2, y + SPACE_SIZE - 2,
        fill=SNAKE_COLOR, outline=SNAKE_OUTLINE, width=2
    )
    snake.squares.insert(0, square)

    snake.move_eyes(x, y)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        play_eat_sound()
        score += 1
        score_label.config(text=f"Score: {score}")
        canvas.delete("food")
        food = Food()
    else:
        canvas.delete(snake.squares[-1])
        snake.squares.pop()
        snake.coordinates.pop()

    if check_collisions(snake):
        game_over()
    else:
        after_id = window.after(SPEED, next_turn, snake, food)


def change_direction(new_dir):
    global direction
    opposites = {"up": "down", "down": "up", "left": "right", "right": "left"}
    if new_dir != opposites.get(direction):
        direction = new_dir


def check_collisions(snake):
    x, y = snake.coordinates[0]

    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True

    for part in snake.coordinates[1:]:
        if x == part[0] and y == part[1]:
            return True

    return False


def game_over():
    global after_id

    if after_id:
        window.after_cancel(after_id)
        after_id = None

    play_game_over_sound()

    canvas.delete("all")
    canvas.create_text(
        GAME_WIDTH/2, GAME_HEIGHT/2,
        text="Game Over 💔",
        font=("Comic Sans MS", 30, "bold"),
        fill=SCORE_COLOR
    )

    # Show start button again
    start_button.pack(pady=20)


def restart_game():
    global snake, food, score, direction, after_id

    if after_id:
        window.after_cancel(after_id)
        after_id = None

    canvas.delete("all")
    score = 0
    direction = "down"
    score_label.config(text=f"Score: {score}")

    snake = Snake()
    food = Food()
    next_turn(snake, food)


def start_game():
    start_button.pack_forget()  # hide start button
    restart_game()  # start fresh game


# Window setup
window = tk.Tk()
window.title("Snake Game")
window.resizable(False, False)
window.configure(bg=BACKGROUND_COLOR)

score = 0
direction = "down"

score_label = tk.Label(
    window,
    text=f"Score: {score}",
    font=("Comic Sans MS", 20, "bold"),
    bg=BACKGROUND_COLOR,
    fg=SCORE_COLOR
)
score_label.pack(pady=10)

canvas = tk.Canvas(
    window,
    bg=BACKGROUND_COLOR,
    width=GAME_WIDTH,
    height=GAME_HEIGHT
)
canvas.pack()

canvas.bind("<Up>", lambda e: change_direction("up"))
canvas.bind("<Down>", lambda e: change_direction("down"))
canvas.bind("<Left>", lambda e: change_direction("left"))
canvas.bind("<Right>", lambda e: change_direction("right"))
canvas.focus_set()

# Start Button
start_button = tk.Button(
    window,
    text="Start Game",
    font=("Comic Sans MS", 15, "bold"),
    bg=BUTTON_COLOR,
    fg=BUTTON_TEXT_COLOR,
    command=start_game
)
start_button.pack(pady=20)

window.mainloop()