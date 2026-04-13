import turtle
import tkinter as tk
import math

#Window
root = tk.Tk()
root.title("Polar Rose Graph")

#Frame
frame = tk.Frame(root)
frame.pack()

#Using Turtle in tkinter with canvas
canvas = tk.Canvas(frame, width=500, height=500)
canvas.pack()

#Turtle
screen = turtle.TurtleScreen(canvas)
screen.bgcolor("Grey")

pen = turtle.RawTurtle(screen)
pen.speed(0)
pen.width(2)
pen.hideturtle()

#(Draw)&&(Update) Functions
def draw():
    pen.clear()
    pen.penup()
    scale = 150

    n = n_slider.get()
    d = d_slider.get()

    for theta in range(0,360*d,2):
        radians = math.radians(theta)
        r = math.cos((n/d) * radians)
        x = r * math.cos(radians) * scale
        y = r * math.sin(radians) * scale
        pen.goto(x,y)
        pen.pendown()
    
def update(*args):
    screen.tracer(0)
    draw()
    screen.update()


#(N) Sliders
n_slider = tk.Scale(root, from_=1, to_=10, orient="horizontal", label="Value of N", command=update)
n_slider.set(2)
n_slider.pack()


#(D) Slider
d_slider = tk.Scale(root, from_=1, to_=10, orient="horizontal", label="Value of D", command=update)
d_slider.set(3)
d_slider.pack()


#Run
root.after(100, update)
root.mainloop()