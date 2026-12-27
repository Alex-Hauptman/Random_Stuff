
import tkinter as tk
import math
from tkinter import colorchooser

# Symmetry Painter
WIDTH = 600
HEIGHT = 600

symmetry_degree = 0
last_x = None
last_y = None
pcol = "blue"


def draw_symmetric_lines(canvas, x1, y1, x2, y2, degree):
    if degree < 1:
        return
    
    orig_x = WIDTH / 2
    orig_y = HEIGHT / 2

    # Angle between each reflection (degree is # of reflections)
    angle = 2 * math.pi / degree

    # Draw rotated copies
    for i in range(degree):
        theta = i * angle
        cos_theta = math.cos(theta)
        sin_theta = math.sin(theta)
        # Translate coordinates relative to center
        dx1 = x1 - orig_x
        dy1 = y1 - orig_y

        dx2 = x2 - orig_x
        dy2 = y2 - orig_y
        # Rotate first point
        new_x1 = orig_x + dx1 * cos_theta - dy1 * sin_theta
        new_y1 = orig_y + dx1 * sin_theta + dy1 * cos_theta
        # Rotate second point
        new_x2 = orig_x + dx2 * cos_theta - dy2 * sin_theta
        new_y2 = orig_y + dx2 * sin_theta + dy2 * cos_theta

        canvas.create_line(new_x1, new_y1,new_x2, new_y2,fill=pcol,width=2,capstyle=tk.ROUND)


def update_symmetry_degree(degree_entry):
    global symmetry_degree
    degree = int(degree_entry.get())
    if degree < 1 or degree > 360:
        return
    symmetry_degree = degree

def init_window():
    global symmetry_degree, last_x, last_y

    root = tk.Tk()
    root.title("Symmetry Painter Thing")

    canvas = tk.Canvas(root,width=WIDTH,height=HEIGHT,bg="white")
    canvas.pack()


    # movement functions

    def on_mouse_press(event):
        global last_x, last_y # store last ones so we draw a line including that point
        last_x = event.x
        last_y = event.y

    def on_mouse_drag(event):
        global last_x, last_y

        if last_x is not None and last_y is not None:
            draw_symmetric_lines(canvas,last_x,last_y,event.x,event.y,symmetry_degree)

        # new last line
        last_x = event.x
        last_y = event.y

    def on_mouse_release(event):
        global last_x, last_y
        last_x = None
        last_y = None

    def change_col():
        global pcol
        color = colorchooser.askcolor(title="Choose a paint color")
        if color[1]:
            pcol = color[1]


    canvas.bind("<Button-1>", on_mouse_press)
    canvas.bind("<B1-Motion>", on_mouse_drag)
    canvas.bind("<ButtonRelease-1>", on_mouse_release)

    # Input
    controls = tk.Frame(root)
    controls.pack(pady=5)

    degree_label = tk.Label(controls,text="Symmetry Degree (1-360):")
    degree_label.pack(side=tk.LEFT, padx=5)

    degree_entry = tk.Entry(controls, width=8)
    degree_entry.insert(0, "6") # default 6
    degree_entry.pack(side=tk.LEFT, padx=5)

    update_button = tk.Button(controls,text="Update Degree",command=lambda: update_symmetry_degree(degree_entry))
    update_button.pack(side=tk.LEFT, padx=5)

    clear_button = tk.Button(controls,text="Clear Canvas",command=lambda: canvas.delete("all"))
    clear_button.pack(side=tk.LEFT, padx=5)

    change_color_button = tk.Button(controls, text="Change Color", command=change_col)
    change_color_button.pack(side=tk.LEFT, padx=5)

    symmetry_degree = 8

    root.mainloop()


if __name__ == "__main__":
    init_window()
