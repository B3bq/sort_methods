import random
import tkinter as TK
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class App(TK.Tk):
    def __init__(self):
        super().__init__()
        self.numbers = []
        self._configure_window()
        self._create_widgets()

    def _configure_window(self):
        self.title("Sort methods")
        self.configure(bg="#f0f0f0")
        self.geometry("800x600")
        self.resizable(False, False)

        style = ttk.Style(self)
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

    def _create_widgets(self):
        ttk.Label(self, text="Enter your numbers:").place(x=28, y=8)
        self.entry_user = ttk.Entry(self, width=30)
        self.entry_user.place(x=28, y=30)
        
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

        ttk.Label(self, text="Number of values:").place(x=28, y=330)
        self.entry = ttk.Entry(self, width=30)
        self.entry.insert(0, "10")
        self.entry.place(x=28, y=350)

        self.generate_btn = ttk.Button(
            self,
            text="Generate and plot",
            command=self._generate_and_plot,
            style="Sort.TButton",
            width=20,
        )
        self.generate_btn.place(x=28, y=380)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().place(x=300, y=30)

        puse_icon = '❚❚'
        self.play_btn = ttk.Button(self, text='▷', width=3)
        self.play_btn.place(x=549, y=450)

        self.next_step_btn = ttk.Button(self, text='⇥', width=3)
        self.next_step_btn.place(x=599, y=450)

        self.previous_step_btn = ttk.Button(self, text='⇤', width=3)
        self.previous_step_btn.place(x=499, y=450)

    @staticmethod
    def generate_random_numbers(count):
        return [random.randint(1, 100) for _ in range(count)]

    def _generate_and_plot(self):
        try:
            count = int(self.entry.get())
            if not 1 <= count <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid count",
                "Enter a whole number between 1 and 100.",
                parent=self,
            )
            return

        self.numbers = self.generate_random_numbers(count)
        self.ax.clear()
        bars = self.ax.bar(range(1, count + 1), self.numbers, color="#5687c5")
        self.ax.set_title("Generated random numbers")
        self.ax.set_ylim(0, max(self.numbers) * 1.15)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        for spine in self.ax.spines.values():
            spine.set_visible(False)

        for bar in bars:
            height = bar.get_height()
            self.ax.annotate(
                str(int(height)),
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                xycoords="data",
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold",
            )

        self.figure.tight_layout()
        self.canvas.draw()


if __name__ == "__main__":
    app = App()
    app.mainloop()