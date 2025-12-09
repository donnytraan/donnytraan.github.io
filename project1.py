# Donny Tran, 10.8.25, this program draws a scenic background with grass, two trees, and a sun. 
# The sun has either a 50/50 chance to be on the left or right side of the scenic background.

from turtle import *

# makes turtle move faster
speed(0)
# set background color
bgcolor("skyblue")
# variable that gets location of the turtle 
location = print(pos())


#moves turtle to 0,0
penup()
goto(-50,-100)
pendown()



# draw house and roof

color("tan")
begin_fill()
for i in range(4):
    forward(100)
    left(360/4)
end_fill()


# moves turtle so it can draw the roof
left(90)
forward(100)
right(90)

# draws the roof

color("brown")
begin_fill()
for i in range(3):
    forward(100)
    left(360/3)
end_fill()

location

# draws the two trees 
penup()
goto(200,-100)
pendown()

# draws trunk
color("brown")
begin_fill()
for i in range(2):
    forward(50)
    left(90)
    forward(100)
    left(90)
end_fill()

# goes to other side of house
penup()
goto(-250,-100)
pendown()

# draws trunk
color("brown")
begin_fill()
for i in range(2):
    forward(50)
    left(90)
    forward(100)
    left(90)
end_fill()

# draws the circles on top of the trunks to make a tree!
penup()
goto(-250 + 50/2, -100 + 100)
pendown()

color("green")
begin_fill()
circle(55)
end_fill()


location

penup()
goto(200 + 50/2, -100 + 100)
pendown()

color("green")
begin_fill()
circle(55)
end_fill()


location


# goes to corner to draw the sun
penup()
goto(-400,300)
pendown()

# draws the sun and decides where to put the sun, 50/50

# Decide where to draw the sun (50/50 chance)
import random
side = random.choice(["left", "right"])
print("The sun is on the", side, "side.")

# conditional statement
if side == "left":
    penup()
    goto(-400,300)
else: 
    penup()
    goto(400,300)

# draws the sun
pendown()
color("gold")
begin_fill()
circle(50)
end_fill()



location



# draws grass

penup()
goto(-500, -500)
pendown()

color("limegreen")
begin_fill()
for i in range(2):
    forward(1000)
    left(90)
    forward(400)
    left(90)
end_fill()


# hides the turtle when it is at the sun
hideturtle()


done()
