# DSA Learning Lab: Sorting Visualizer

A beginner-friendly desktop project built with Python and Tkinter. It visualizes Bubble Sort, Selection Sort, and Insertion Sort one operation at a time.

## Run

1. Install Python 3 if it is not already installed.
2. Open a terminal in this folder.
3. Run `python main.py` (on some Windows installations, use `py main.py`).

Tkinter is included with most standard Python installations. No third-party packages are needed.

## Use

- Choose an algorithm from the dropdown.
- Enter comma-separated integers and select **Load values**, or use **Randomize**.
- Select **Start animation** to play or pause, **Next step** to inspect one operation, and **Reset** to begin again.
- Inputs are limited to 30 integers so their values remain readable in the chart.

## Algorithms

| Algorithm | Average / worst time | Extra space |
| --- | --- | --- |
| Bubble Sort | O(n²) / O(n²) | O(1) |
| Selection Sort | O(n²) / O(n²) | O(1) |
| Insertion Sort | O(n²) / O(n²) | O(1) |

The sorting generators yield intermediate array states, keeping the algorithm logic separate from the Tkinter display.
