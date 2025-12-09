'''
Donny Tran
Project 2 - Variation 2
I created a classic scene, picturing a nice house in a nice area with a nice sky and trees. However... Something may be lurking in the trees...

'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math


def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()



def draw_scene(t):
    """
    Draw a simple outdoor scene using modular shape helpers.
    Approach:
      - Use jump_to(...) to move without drawing (pen-up) for precise placement
      - Compose the scene from already defined functions (square, rectangle, triangle, circle, polygon)
      - Build the scene in logical sections (house, mailbox, door/window, terrain, sun, trees, figures)
      - Prefer short, purpose-driven comments that explain structure and intent
    """

    # --- House base & roof ---
    jump_to(t, -100, 100)                     # Position at house lower-left
    draw_square(t, 200, fill_color="yellow")  # House body
    draw_triangle(t, 200, fill_color="green") # Roof 

    # --- Mailbox ---
    jump_to(t, 200, 0)                        # Mailbox post position
    draw_rectangle(t, 20, 100, fill_color="brown")
    jump_to(t, 190, 0)                        # Mailbox box
    draw_rectangle(t, 50, 20, fill_color="grey")
    jump_to(t, 220, -5)                       # Mailbox flag
    draw_rectangle(t, 15, 10, fill_color="red")

    # --- Door & handle ---
    jump_to(t, -25, 0)                        # Door position (centered on house)
    draw_rectangle(t, 50, 100, fill_color="brown")
    jump_to(t, 15, -50)                       # Handle/knob
    draw_square(t, 10, fill_color="gold")

    # --- Window (octagon) ---
    jump_to(t, -10, 60)                       # Window center area
    draw_polygon(t, 8, 20, fill_color="cyan") # Regular octagon window

    # --- Grass / ground plane ---
    jump_to(t, 500, -100)
    draw_rectangle(t, -1000, 400, fill_color="forest green")

    # --- Sun ---
    jump_to(t, -400, 300)
    draw_circle(t, 40, fill_color="antiquewhite1")

    # --- Trees (trunks + canopy) ---
    jump_to(t, -400, 0)                       # Tree 1 trunk
    draw_rectangle(t, 40, 100, fill_color="brown")
    jump_to(t, -380, -25)                      # Tree 1 canopy
    draw_circle(t, 50, fill_color="green")

    jump_to(t, -250, 0)                        # Tree 2 trunk
    draw_rectangle(t, 40, 100, fill_color="brown")
    jump_to(t, -230, -25)                      # Tree 2 canopy
    draw_circle(t, 50, fill_color="green")

    # --- Stick figures (named "killers") ---
    # Figure 1: head, eyes, body
    jump_to(t, -300, -30)
    draw_circle(t, 20, fill_color="black")     # Head
    jump_to(t, -305, -10)
    draw_circle(t, 5, fill_color="red")        # Left eye
    jump_to(t, -290, -10)
    draw_circle(t, 5, fill_color="red")        # Right eye
    jump_to(t, -305, -10)
    draw_rectangle(t, 10, 90, fill_color="black")  # Body

    # Figure 2: head, eyes, body
    jump_to(t, 310, -30)
    draw_circle(t, 20, fill_color="black")     # Head
    jump_to(t, 305, -10)
    draw_circle(t, 5, fill_color="red")        # Left eye
    jump_to(t, 320, -10)
    draw_circle(t, 5, fill_color="red")        # Right eye
    jump_to(t, 307, -10)
    draw_rectangle(t, 10, 90, fill_color="black")  # Body

    # --- Hide cursor off-canvas when done ---
    jump_to(t, 1000, 1000)





    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("blue4")
    
    
    
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()


if __name__ == "__main__":
    main()
