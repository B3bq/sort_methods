import tkinter as TK
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

def generate_random_numbers():
    # Generate a list of 10 random numbers between 1 and 100
    random_numbers = [random.randint(1, 100) for _ in range(10)]
    return random_numbers

def _quit():
    root.quit()
    root.destroy()

if __name__ == "__main__":
    root = TK.Tk()
    root.title("Random Number Generator")

    # Create a label to display the random numbers
    label = TK.Label(root, text="Random Numbers: " + str(generate_random_numbers()))
    label.pack(pady=10)

    # Create a button to generate new random numbers
    def update_numbers():
        new_numbers = generate_random_numbers()
        label.config(text="Random Numbers: " + str(new_numbers))

    fig = Figure(figsize=(5, 4), dpi=100)
    t = np.arange(0, 3, .01)
    fig.add_subplot(111).plot(t, 2 * np.sin(2 * np.pi * t))

    canvas = FigureCanvasTkAgg(fig, master=root)  # A tk.DrawingArea.
    canvas.draw()
    canvas.get_tk_widget().pack(side=TK.TOP, fill=TK.BOTH, expand=1)

    button = TK.Button(root, text="Generate New Numbers", command=update_numbers)
    button.pack(pady=10)

    # Create a button to quit the application
    quit_button = TK.Button(root, text="Quit", command=_quit)
    quit_button.pack(pady=10)

    root.mainloop()