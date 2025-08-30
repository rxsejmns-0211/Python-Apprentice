
""""
More Efficient Turtles

Use what you've learned about functions and variables to make a program that
can draw a square, pentagon, and hexagon with a single function
"""


import turtle                           # Tell Python we want to work with the turtle
turtle.setup(600,600,0,0)               # Set the size of the window

tina = turtle.Turtle()                  # Create a turtle named tina

tina.shape('turtle')                    # Set the shape of the turtle to a turtle
tina.speed(2) 
tina.pencolor('red')                          # Make the turtle move as fast, but not too fast. 

def draw_polygon(sides):

    angle = 60 # Calculate angle from number of sides
    for i in range(4):                 # Loop through the number of sides
        tina.forward(150)                              # Move tina forward by the forward distance
        tina.left(90) 
                          # Turn tina left by the left turn


 
tina.penup()                       # Draw a square

tina.goto(90,60)
tina.pencolor('orange')
tina.pendown()
draw_polygon('square')
tina.penup()
tina.pencolor('yellow')
tina.goto(90,15) 
tina.pendown()                                     # Move tina to another spot on the screen

draw_polygon('pentagon')                        # Draw a pentagon

...                                      # Move tina to another spot on the screen

draw_polygon(...)                        # Draw a hexagon


turtle.exitonclick()                     # Close the window when we click on it
