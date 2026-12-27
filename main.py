import tkinter as TK
import tkinter.ttk as ttk
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

from methods.bubble import BubbleSort
from methods.selection import SelectionSort
from methods.insertion import InsertionSort
from methods.linear import LinearSearch
from methods.binary import BinarySearch


def generate_random_numbers():
    # Generate a list of 10 random numbers between 1 and 100
    random_numbers = [random.randint(1, 100) for _ in range(10)]
    return random_numbers


class App(TK.Tk):
    def __init__(self):
        super().__init__()

        self.title("Sort methods")
        self.configure(bg="#f0f0f0")
        self.geometry("800x600")

        geometryX = 0
        geometryY = 0

        self.geometry("+%d+%d" % (geometryX, geometryY))
        
        style  = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")
        
        style.configure(
            "Sort.TButton",
            background="#c4c4c4",
            foreground="#000",
            font=("Arial", 12),
            padding=(10, 6),
        )
        style.map(
            "Sort.TButton",
            background=[("active", "#878787")],
            foreground=[("active", "#000")],
        )

        buttons = (
            ("bubble_btn", "Bubble Sort"),
            ("selection_btn", "Selection Sort"),
            ("insertion_btn", "Insertion Sort"),
            ("linear_btn", "Linear Search"),
            ("binary_btn", "Binary Search"),
        )
        for index, (attribute, label) in enumerate(buttons):
            button = ttk.Button(
                self,
                text=label,
                command=lambda name=label: print(f"{name} button clicked"),
                style="Sort.TButton",
                width=20,
            )
            button.place(x=28, y=78 + index * 39)
            setattr(self, attribute, button)

        self.entry = ttk.Entry(self, width=30)
        self.entry.place(x=28, y=30)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()

        self.canvas.get_tk_widget().place(x=300, y=30)
        


if __name__ == "__main__":
    app = App()
    app.mainloop()