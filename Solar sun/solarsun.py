import turtle
import colorsys

# screen setup
screen = turtle.Screen()
screen.bgcolor("silver")  # background color set to a fiery orange-red to match the sun flare theme
screen.title("The Solar Singularity (Sun Flare Core)")

# turtle setup
t = turtle.Turtle()
t.speed(5)          # fastest speed
turtle.delay(0)     # to turn off animation delay
t.width(6)

# hue setup for generating vibrant colors
# this will cycle through red, yellow, and orange shades
n = 200  # number of loops

for i in range(380):
    # generate vibrant colors using colorsys
    # hsv_to_rgb range is typically from 0 to 0.18 for red-yellow-orange shades
    hue = (i % n) / n * 0.18  
    rgb = colorsys.hsv_to_rgb(hue, 1, 1)
    t.color(rgb)
    
    # logic for creating geometric patterns
    t.forward(i * 1.5)
    t.left(145)        # this angle creates the spiral design
    t.forward(i * 0.5)
    t.right(45)

# keep the screen open after the drawing is complete
turtle.done()