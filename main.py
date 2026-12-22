import tkinter as TK
import tkinter.ttk as ttk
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


if __name__ == "__main__":
    root = TK.Tk()
    root.title("Sort methods")
    style = ttk.Style()
    root.configure(bg="#000")
    style.configure("TButton", padding=6, relief="flat", background="#ccc")


    button = ttk.Button(root, text="Bubble Sort", command=lambda: print('Bubble Sort button clicked'), style="TButton")
    button.pack()

    button = ttk.Button(root, text="Selection Sort", command=lambda: print('Selection Sort button clicked'), style="TButton")
    button.pack()

    button = ttk.Button(root, text="Insertion Sort", command=lambda: print('Insertion Sort button clicked'), style="TButton")
    button.pack()

    button = ttk.Button(root, text="Linear Search", command=lambda: print('Linear Search button clicked'), style="TButton")
    button.pack()

    button = ttk.Button(root, text="Binary Search", command=lambda: print('Binary Search button clicked'), style="TButton")
    button.pack()

    fig = Figure(figsize=(5, 4), dpi=100)
    t = np.arange(0, 3, .01)
    fig.add_subplot(111).plot(t, 2 * np.sin(2 * np.pi * t))

    canvas = FigureCanvasTkAgg(fig, master=root)  # A tk.DrawingArea.
    canvas.draw()
    canvas.get_tk_widget().pack(side=TK.TOP, fill=TK.BOTH, expand=1)

    root.mainloop()