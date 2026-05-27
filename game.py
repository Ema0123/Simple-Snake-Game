# Program in Python to create a Snake Game
#Fork created during a Civic Education class — Class III C, Computer Science, ITIS Galilei, Livorno, Italy

#Changed / to // (integer division) to ensure random.randint receives integer arguments, as required in Python 3.

import random
from tkinter import *

# Initialising Dimensions of Game
WIDTH = 750 #widther screen
HEIGHT = 750 #heighter screen
SPEED = 80 #faster
SPACE_SIZE = 20
BODY_SIZE = 100 #longest starting snake
SNAKE = "#DC143C" #changed snake color
FOOD = "#FFA07A" #changed food color
BACKGROUND = "#FFFFFF" #changed background color


# Class to design the snake
class Snake:

    def __init__(self):
        self.body_size = BODY_SIZE
        self.coordinates = []
        self.squares = []
        for i in range(0, BODY_SIZE):
            self.coordinates.append([0, 0])
        for x, y in self.coordinates:
            square = canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE, tag="snake"
            )
            self.squares.append(square)


# Class to design the food
class Food:

    def __init__(self):
        x = random.randint(0, (WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
        self.coordinates = [x, y]
        canvas.create_oval(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD, tag="food"
        )


# Function to check the next move of snake
def next_turn(snake, food):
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
        x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE
    )
    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text="Points:{}".format(score))
        canvas.delete("food")
        food = Food()

        # Each time the snake eats it decreases
        for _ in range(2):
            if len(snake.coordinates) > 1:
                del snake.coordinates[-1]
                canvas.delete(snake.squares[-1])
                del snake.squares[-1]
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    # If you win
    if len(snake.coordinates) <= 1:
        canvas.delete(ALL)
        canvas.create_text(
            canvas.winfo_width() / 2,
            canvas.winfo_height() / 2,
            font=("consolas", 50),
            text="You Win!",
            fill="blue",
            tag="vittoria",
        )
    # if you lose
    elif check_collisions(snake):
        game_over()
    #if nothing's happened
    else:
        window.after(SPEED, next_turn, snake, food)


# Function to control direction of snake
def change_direction(new_direction):
    global direction
    if new_direction == "left":
        if direction != "right":
            direction = new_direction
    elif new_direction == "right":
        if direction != "left":
            direction = new_direction
    elif new_direction == "up":
        if direction != "down":
            direction = new_direction
    elif new_direction == "down":
        if direction != "up":
            direction = new_direction


# function to check snake's collision and position
def check_collisions(snake):
    x, y = snake.coordinates[0]
    if x < 0 or x >= WIDTH:
        return True
    elif y < 0 or y >= HEIGHT:
        return True
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    return False


# Function to control everything
def game_over():
    canvas.delete(ALL)
    canvas.create_text(
        canvas.winfo_width() / 2,
        canvas.winfo_height() / 2,
        font=("consolas", 50),
        text="Game Over",
        fill="orange", #change the color of the game over
        tag="gameover",
    )


# Giving title to the gaming window
window = Tk()
window.title("Snake")

score = 0
direction = "down"

# Display of Points Scored in Game
label = Label(window, text="Points:{}".format(score), font=("consolas", 25))
label.pack()
canvas = Canvas(window, bg=BACKGROUND, height=HEIGHT, width=WIDTH)
canvas.pack()

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.bind("<Left>", lambda event: change_direction("left"))
window.bind("<Right>", lambda event: change_direction("right"))
window.bind("<Up>", lambda event: change_direction("up"))
window.bind("<Down>", lambda event: change_direction("down"))

snake = Snake()
food = Food()

next_turn(snake, food)

window.mainloop()
