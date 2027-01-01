import random
import tkinter as TK
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from methods.bubble import BubbleSort
from methods.binary import BinarySearch
from methods.insertion import InsertionSort
from methods.linear import LinearSearch
from methods.selection import SelectionSort

class App(TK.Tk):
    def __init__(self):
        super().__init__()
        self.numbers = []
        self.selected_method = None
        self.target = None
        self.snapshots = []
        self.step_index = 0
        self.animation_id = None
        self.animation_running = False
        self._configure_window()
        self._create_widgets()

    def _configure_window(self):
        self.title("Sort methods")
        self.configure(bg="#f0f0f0")
        self.geometry("850x600")
        self.resizable(False, False)

        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure(
            "Sort.TButton",
            background="#c4c4c4",
            foreground="#000",
            font=("Arial", 12),
            padding=(10, 6)
        )
        style.map(
            "Sort.TButton",
            background=[("active", "#878787")],
            foreground=[("active", "#000")]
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
                command=lambda name=label: self._select_method(name),
                style="Sort.TButton",
                width=20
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
            width=20
        )
        self.generate_btn.place(x=28, y=380)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.ax.axis('off')
        self.ax.text(
            0.5, 0.5,
            'Pick a sort/search method',
            ha='center',
            va='center',
            fontsize=20,
            transform=self.ax.transAxes
        )
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().place(x=300, y=30)

        self.step_label = ttk.Label(
            self,
            text="Comments will appear here",
            font=("Arial", 12),
            borderwidth=3,
            relief="solid",
            anchor="center",
            width=54,
            padding=5
        )
        self.step_label.place(x=300, y=450)

        self.play_btn = ttk.Button(self, text='▷', command=self._toggle_animation, width=6)
        self.play_btn.place(x=530, y=500)

        self.next_step_btn = ttk.Button(self, text='⇥', command=self._next_step, width=6)
        self.next_step_btn.place(x=590, y=500)
        self.previous_step_btn = ttk.Button(self, text='⇤', command=self._previous_step, width=6)
        self.previous_step_btn.place(x=470, y=500)

    @staticmethod
    def generate_random_numbers(count):
        return [random.randint(1, 100) for _ in range(count)]

    def _generate_and_plot(self):
        try:
            count = int(self.entry.get())
            if not 1 <= count <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid count", "Enter a whole number between 1 and 100.", parent=self)
            return

        self.numbers = self.generate_random_numbers(count)
        self.target = None
        self._stop_animation()
        if self.selected_method:
            self._build_snapshots()
            self._set_step(0)
        else:
            self.snapshots = []
            self.step_index = 0
            self._plot_snapshot(self.numbers, set(), "Generated random numbers")

    def _ensure_numbers(self):
        if not self.numbers:
            count = int(self.entry.get()) if self.entry.get().isdigit() else 10
            count = min(100, max(1, count))
            self.numbers = self.generate_random_numbers(count)

    def _select_method(self, method_name):
        self._stop_animation()
        self.selected_method = method_name
        self._ensure_numbers()

        for attribute, label in (
            ("bubble_btn", "Bubble Sort"),
            ("selection_btn", "Selection Sort"),
            ("insertion_btn", "Insertion Sort"),
            ("linear_btn", "Linear Search"),
            ("binary_btn", "Binary Search")):
            getattr(self, attribute).configure(text=(label + "  ●" if label == method_name else label))

        self._build_snapshots()
        self._set_step(0)

    def _build_snapshots(self):
        if not self.numbers:
            self.snapshots = []
            return

        if self.selected_method == "Bubble Sort":
            bubble = BubbleSort()
            self.snapshots = bubble.bubble_trace(self.numbers.copy())
        elif self.selected_method == "Selection Sort":
            selection = SelectionSort()
            self.snapshots = selection.selection_trace(self.numbers.copy())
        elif self.selected_method == "Insertion Sort":
            insertion = InsertionSort()
            self.snapshots = insertion.insertion_trace(self.numbers.copy())
        elif self.selected_method == "Linear Search":
            linear = LinearSearch()
            self.target = random.choice(self.numbers)
            self.snapshots = linear.linear_trace(self.numbers.copy(), self.target)
        elif self.selected_method == "Binary Search":
            binary = BinarySearch()
            data = sorted(self.numbers)
            self.target = random.choice(data)
            self.snapshots = binary.binary_trace(data, self.target)

    def _toggle_animation(self):
        if self.animation_running:
            self._stop_animation()
            return
        if not self.snapshots:
            self._ensure_numbers()
            self._build_snapshots()
            self._set_step(0)
        if not self.snapshots:
            return
        if self.step_index >= len(self.snapshots) - 1:
            self._set_step(0)
        self.animation_running = True
        self.play_btn.configure(text="❚❚")
        self._animation_step()

    def _animation_step(self):
        if not self.animation_running:
            return
        if self.step_index < len(self.snapshots) - 1:
            self._set_step(self.step_index + 1)
            self.animation_id = self.after(350, self._animation_step)
        else:
            self._stop_animation()

    def _stop_animation(self):
        if self.animation_id is not None:
            self.after_cancel(self.animation_id)
            self.animation_id = None
        self.animation_running = False
        self.play_btn.configure(text="▷")

    def _next_step(self):
        self._stop_animation()
        if not self.snapshots:
            self._ensure_numbers()
            self._build_snapshots()
        if self.step_index < len(self.snapshots) - 1:
            self._set_step(self.step_index + 1)

    def _previous_step(self):
        self._stop_animation()
        if self.step_index > 0:
            self._set_step(self.step_index - 1)

    def _set_step(self, index):
        if not self.snapshots:
            return
        self.step_index = max(0, min(index, len(self.snapshots) - 1))
        state = self.snapshots[self.step_index]

        if self.selected_method:
            title = f"{self.selected_method} - Step {self.step_index + 1}"
        else:
            title = "Generated random numbers"
        if state["message"]:
            title = f"{title}"

        self._step_comment(state["message"])
        self._plot_snapshot(state["values"], state["active"], title, state["found"])

    def _plot_snapshot(self, values, active_indices, title, found_index=None):
        self.ax.clear()
        colors = []
        for index in range(len(values)):
            if found_index is not None and index == found_index:
                colors.append("#2a9d8f")
            elif index in active_indices:
                colors.append("#f4a261")
            else:
                colors.append("#5687c5")

        bars = self.ax.bar(range(1, len(values) + 1), values, color=colors)
        self.ax.set_title(title)
        self.ax.set_ylim(0, max(values) * 1.15 if values else 1)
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
                fontweight="bold"
            )

        self.figure.tight_layout()
        self.canvas.draw()

    def _step_comment(self, text):
        self.step_label.configure(text=text)

if __name__ == "__main__":
    app = App()
    app.mainloop()