"""
Christmas Tree Generator
------------------------
A Python script that uses the built-in `turtle` graphics library to draw 
a colorful, star-shaped Christmas tree with a festive greeting.

How to run:
    uv run main.py

Author: frantizek
"""

import turtle
import random

# ==============================================================================
# CONFIGURATION & CUSTOMIZATION
# ==============================================================================
# Tweak these values to change the look of your tree!

# 1. COLORS: Define available palettes.

PALETTES = {
    "default": ["red", "green", "gold", "cyan", "magenta", "orange"],
    "christmas": ["red", "green"],
    "basic": [
        "red", "green", "blue", "yellow",
        "orange", "purple", "pink", "brown",
    ],
    "neutral": [
        "black", "white", "gray", "grey",
        "silver", "snow", "ivory", "beige",
    ],
    "blue": [
        "navy", "navyblue", "skyblue", "lightblue",
        "steelblue", "royalblue", "dodgerblue", "midnightblue",
    ],
    "green": [
        "limegreen", "forestgreen", "darkgreen", "lightgreen",
        "seagreen", "springgreen", "olive", "chartreuse",
    ],
    "red_pink": [
        "darkred", "firebrick", "crimson", "salmon",
        "tomato", "hotpink", "deeppink", "lightpink",
    ],
    "purple": [
        "violet", "magenta", "orchid", "plum",
        "thistle", "lavender", "mediumpurple",
    ],
    "yellow_orange": [
        "gold", "goldenrod", "khaki", "lightyellow",
        "coral", "darkorange", "peachpuff",
    ],
    "brown": [
        "tan", "chocolate", "sienna", "peru",
        "wheat", "burlywood", "saddlebrown",
    ],
    "cyan": [
        "cyan", "turquoise", "aquamarine",
        "paleturquoise", "darkcyan",
    ],
}

PALETTES["all"] = list(dict.fromkeys(
    color
    for colors in PALETTES.values()
    for color in colors
))

# 2. COLORS: Uncomment one palette to activate it.

# TREE_COLORS = PALETTES["default"]
# TREE_COLORS = PALETTES["christmas"]
# TREE_COLORS = PALETTES["basic"]
# TREE_COLORS = PALETTES["neutral"]
# TREE_COLORS = PALETTES["blue"]
# TREE_COLORS = PALETTES["green"]
# TREE_COLORS = PALETTES["red_pink"]
# TREE_COLORS = PALETTES["purple"]
# TREE_COLORS = PALETTES["yellow_orange"]
# TREE_COLORS = PALETTES["brown"]
TREE_COLORS = PALETTES["cyan"]
# TREE_COLORS = PALETTES["all"]

TOPPER_COLOR = "gold"
TEXT_COLOR_PRIMARY = "gold"
TEXT_COLOR_SECONDARY = "white"
BACKGROUND_COLOR = "#071b16"  # Dark forest green

# 3. SIZE & SHAPE:
# - TREE_ROWS: How many rows of stars (default 8).
# - STAR_SIZE: Size of the small stars (default 18).
# - SPACING: Distance between stars (default 35).
TREE_ROWS = 8
STAR_SIZE = 18
STAR_SPACING = 35
ROW_HEIGHT = 32

# 4. POSITIONING:
# - START_Y: The Y coordinate for the top row of the tree.
START_Y = 230
# - TOPPER_Y: The Y coordinate for the big star on top.
TOPPER_Y = 275
# - TOPPER_SIZE: Size of the big star.
TOPPER_SIZE = 40


# ==============================================================================
# DRAWING FUNCTIONS
# ==============================================================================

def draw_star(turtle_obj, x, y, size, color):
    """
    Draws a 5-pointed star centered at the given (x, y) coordinates.
    
    Args:
        turtle_obj: The turtle.Turtle instance doing the drawing.
        x (float): The center X coordinate.
        y (float): The center Y coordinate.
        size (float): The length of each point of the star.
        color (str): The fill color (e.g., 'red', '#FF0000').
    """
    turtle_obj.penup()
    # We subtract half the size to ensure the star is drawn CENTERED on (x, y)
    # rather than starting from its bottom-left corner.
    turtle_obj.goto(x - size / 2, y - size / 2)
    turtle_obj.setheading(0)
    turtle_obj.color(color)
    turtle_obj.begin_fill()

    for _ in range(5):
        turtle_obj.forward(size)
        turtle_obj.right(144)  # 144 degrees creates a perfect 5-point star

    turtle_obj.end_fill()


def draw_trunk(turtle_obj):
    """Draws the three vertical gold lines that make up the tree trunk."""
    turtle_obj.color("gold")
    turtle_obj.pensize(7)

    # Draw three parallel lines at x = -12, 0, and 12
    for x_pos in [-12, 0, 12]:
        turtle_obj.penup()
        turtle_obj.goto(x_pos, -30)
        turtle_obj.pendown()
        turtle_obj.goto(x_pos, -85)


def draw_text(turtle_obj):
    """Draws the 'Merry Christmas' greeting at the bottom."""
    # Main greeting
    turtle_obj.penup()
    turtle_obj.goto(0, -145)
    turtle_obj.color(TEXT_COLOR_PRIMARY)
    turtle_obj.write(
        #"MERRY CHRISTMAS", 
        "HAPPY HOLIDAYS",
        align="center",
        font=("Arial", 24, "bold")
    )

    # Sub-greeting
    turtle_obj.goto(0, -180)
    turtle_obj.color(TEXT_COLOR_SECONDARY)
    turtle_obj.write(
        "Wishing You Joy & Happiness!", 
        align="center",
        font=("Arial", 12, "italic")
    )


def draw_tree(turtle_obj):
    """
    Draws the main body of the tree using a nested loop.
    
    Math explanation:
    - The outer loop iterates through each row (0 to 7).
    - The inner loop iterates through the columns in that row (row + 1 stars).
    - x = (col - row / 2) * SPACING: This centers each row. As the row number 
      increases, we shift the starting point left by half a step to form a triangle.
    """
    for row in range(TREE_ROWS):
        for col in range(row + 1):
            # Calculate centered X and descending Y
            x = (col - row / 2) * STAR_SPACING
            y = START_Y - row * ROW_HEIGHT

            # Pick a random color from our configured palette
            color = random.choice(TREE_COLORS)
            draw_star(turtle_obj, x, y, STAR_SIZE, color)


# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

def main():
    """Initialize the screen, set up the turtle, and run the drawing functions."""
    # 1. Setup Screen
    screen = turtle.Screen()
    screen.bgcolor(BACKGROUND_COLOR)
    screen.title("Christmas Tree Generator")

    # 2. Setup Turtle
    t = turtle.Turtle()
    t.speed(0)          # 0 is the fastest speed (instant drawing)
    t.hideturtle()      # Hide the turtle icon while drawing

    try:
        # 3. Draw Elements
        draw_tree(t)
        draw_star(t, 0, TOPPER_Y, TOPPER_SIZE, TOPPER_COLOR)  # The big star on top
        draw_trunk(t)
        draw_text(t)

        # 4. Keep window open until clicked
        turtle.done()
    except turtle.Terminator:
        # Exit cleanly if the user closes the window before drawing finishes
        pass


if __name__ == "__main__":
    main()
