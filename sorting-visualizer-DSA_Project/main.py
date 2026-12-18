"""A beginner-friendly Tkinter visualizer for three sorting algorithms."""
import random
import tkinter as tk
from tkinter import messagebox, ttk


def bubble_sort(values):
    a = values[:]
    for end in range(len(a) - 1, 0, -1):
        changed = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                changed = True
                yield a[:], (i, i + 1), "Swap adjacent values"
            else:
                yield a[:], (i, i + 1), "Compare adjacent values"
        if not changed:
            break
    yield a[:], (), "Array sorted"


def selection_sort(values):
    a = values[:]
    for start in range(len(a)):
        smallest = start
        for i in range(start + 1, len(a)):
            yield a[:], (smallest, i), "Find the smallest remaining value"
            if a[i] < a[smallest]:
                smallest = i
        if smallest != start:
            a[start], a[smallest] = a[smallest], a[start]
            yield a[:], (start, smallest), "Place the next smallest value"
    yield a[:], (), "Array sorted"


def insertion_sort(values):
    a = values[:]
    for i in range(1, len(a)):
        value, j = a[i], i
        while j > 0 and a[j - 1] > value:
            a[j] = a[j - 1]
            j -= 1
            yield a[:], (j, j + 1), "Shift a larger value to the right"
        a[j] = value
        yield a[:], (j, i), "Insert value into its sorted position"
    yield a[:], (), "Array sorted"


ALGORITHMS = {"Bubble Sort": bubble_sort, "Selection Sort": selection_sort, "Insertion Sort": insertion_sort}
BG = "#0f172a"


class App:
    def __init__(self, root):
        self.root = root
        root.title("DSA Learning Lab — Sorting Visualizer")
        root.geometry("900x620")
        root.minsize(700, 500)
        root.configure(bg=BG)
        self.values = [random.randint(10, 100) for _ in range(24)]
        self.steps = None
        self.after_id = None
        self.running = False
        self.highlight = ()
        self._ui()
        self.draw()

    def _ui(self):
        outer = tk.Frame(self.root, bg=BG, padx=24, pady=20)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="Sorting Visualizer", font=("Segoe UI", 24, "bold"), fg="#e2e8f0", bg=BG).pack(anchor="w")
        tk.Label(outer, text="Watch how each algorithm compares and rearranges values.", font=("Segoe UI", 11), fg="#94a3b8", bg=BG).pack(anchor="w", pady=(3, 16))
        row = tk.Frame(outer, bg=BG)
        row.pack(fill="x", pady=(0, 14))
        tk.Label(row, text="Algorithm", fg="#e2e8f0", bg=BG).pack(side="left")
        self.algorithm = tk.StringVar(value="Bubble Sort")
        ttk.Combobox(row, textvariable=self.algorithm, values=list(ALGORITHMS), state="readonly", width=17).pack(side="left", padx=(8, 14))
        self.entry = tk.StringVar(value=", ".join(map(str, self.values)))
        tk.Entry(row, textvariable=self.entry, width=32, font=("Consolas", 10)).pack(side="left", padx=(0, 7))
        self.button(row, "Load values", self.load).pack(side="left", padx=3)
        self.button(row, "Randomize", self.randomize).pack(side="left", padx=3)
        self.canvas = tk.Canvas(outer, bg="#111c31", height=330, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda _e: self.draw())
        self.status = tk.StringVar(value="Ready. Enter up to 30 integers, then start or step through the sort.")
        tk.Label(outer, textvariable=self.status, anchor="w", fg="#cbd5e1", bg=BG).pack(fill="x", pady=12)
        actions = tk.Frame(outer, bg=BG)
        actions.pack(fill="x")
        self.start_button = self.button(actions, "Start animation", self.start)
        self.start_button.pack(side="left", padx=(0, 7))
        self.button(actions, "Next step", self.step).pack(side="left", padx=7)
        self.button(actions, "Reset", self.reset).pack(side="left", padx=7)
        tk.Label(outer, text="Gray: unsorted     Orange: current comparison     Green: sorted", fg="#94a3b8", bg=BG).pack(anchor="w", pady=(10, 0))

    @staticmethod
    def button(parent, label, command):
        return tk.Button(parent, text=label, command=command, bg="#2563eb", fg="white", activebackground="#1d4ed8", relief="flat", padx=11, pady=7, cursor="hand2")

    def draw(self):
        if not hasattr(self, "canvas"):
            return
        c = self.canvas
        c.delete("all")
        if not self.values:
            return
        width, height = max(c.winfo_width(), 1), max(c.winfo_height(), 1)
        gap = 5
        bar_width = max(2, (width - gap * (len(self.values) + 1)) / len(self.values))
        max_value = max(max(self.values), 1)
        baseline, usable = height - 28, height - 60
        for i, value in enumerate(self.values):
            x1 = gap + i * (bar_width + gap)
            y1 = baseline - value / max_value * usable
            color = "#22c55e" if self.steps is None and self.status.get().startswith("Finished") else "#f59e0b" if i in self.highlight else "#64748b"
            c.create_rectangle(x1, y1, x1 + bar_width, baseline, fill=color, outline="")
            c.create_text(x1 + bar_width / 2, baseline + 12, text=str(value), fill="#cbd5e1", font=("Segoe UI", 8))

    def load(self):
        self.stop()
        try:
            values = [int(part.strip()) for part in self.entry.get().split(",") if part.strip()]
            if not values or len(values) > 30:
                raise ValueError("Enter between 1 and 30 comma-separated integers.")
        except ValueError as error:
            messagebox.showerror("Invalid values", str(error))
            return
        self.values = values
        self.reset()

    def randomize(self):
        self.values = [random.randint(10, 100) for _ in range(24)]
        self.entry.set(", ".join(map(str, self.values)))
        self.reset()

    def reset(self):
        self.stop()
        self.steps = None
        self.highlight = ()
        self.status.set("Ready. Choose an algorithm, then start or step through it.")
        self.draw()

    def prepare(self):
        if self.steps is None:
            self.steps = iter(ALGORITHMS[self.algorithm.get()](self.values))

    def step(self):
        self.stop()
        self.prepare()
        try:
            self.values, self.highlight, text = next(self.steps)
            self.status.set(text)
        except StopIteration:
            self.steps = None
            self.status.set("Finished. Reset or load new values to try again.")
        self.draw()

    def start(self):
        if self.running:
            self.stop()
            return
        self.prepare()
        self.running = True
        self.start_button.configure(text="Pause")
        self.animate()

    def animate(self):
        if not self.running:
            return
        try:
            self.values, self.highlight, text = next(self.steps)
            self.status.set(text)
            self.draw()
            self.after_id = self.root.after(220, self.animate)
        except StopIteration:
            self.stop()
            self.steps = None
            self.status.set("Finished. Reset or load new values to try again.")
            self.draw()

    def stop(self):
        self.running = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        if hasattr(self, "start_button"):
            self.start_button.configure(text="Start animation")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
