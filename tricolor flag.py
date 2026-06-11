import tkinter as tk

CANVAS_WIDTH = 400
CANVAS_HEIGHT = 400


def draw_tricolor_flag(canvas):
    third = CANVAS_HEIGHT / 3
    # top stripe (black)
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, third, fill="black", outline="")
    # middle stripe (yellow)
    canvas.create_rectangle(0, third, CANVAS_WIDTH, 2 * third, fill="yellow", outline="")
    # bottom stripe (purple)
    canvas.create_rectangle(0, 2 * third, CANVAS_WIDTH, CANVAS_HEIGHT, fill="purple", outline="")

    # Draw a circle that exactly touches top and bottom of the middle stripe.
    radius = third / 2
    cx = CANVAS_WIDTH / 2
    cy = CANVAS_HEIGHT / 2
    canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius, fill="white", outline="")


def main():
    root = tk.Tk()
    root.title("Tricolor Flag")
    canvas = tk.Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT)
    canvas.pack()
    draw_tricolor_flag(canvas)
    root.mainloop()


if __name__ == "__main__":
    main()