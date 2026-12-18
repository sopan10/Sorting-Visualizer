import random
import time
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="DSA Learning Lab — Sorting Visualizer", layout="wide")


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


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
}


def initialize():
    if "values" not in st.session_state:
        st.session_state["values"] = [random.randint(10, 100) for _ in range(24)]
    if "steps" not in st.session_state:
        st.session_state.steps = None
    if "highlight" not in st.session_state:
        st.session_state.highlight = ()
    if "status" not in st.session_state:
        st.session_state.status = "Ready. Choose an algorithm, then start or step through it."
    if "algorithm" not in st.session_state:
        st.session_state.algorithm = "Bubble Sort"


def reset_steps():
    st.session_state.steps = None
    st.session_state.highlight = ()
    st.session_state.status = "Ready. Choose an algorithm, then start or step through it."


def prepare_steps():
    if st.session_state.steps is None:
        st.session_state.steps = iter(ALGORITHMS[st.session_state.algorithm](st.session_state["values"]))


def advance():
    prepare_steps()
    try:
        values, highlight, message = next(st.session_state.steps)
        st.session_state["values"] = values
        st.session_state.highlight = highlight
        st.session_state.status = message
        return True
    except StopIteration:
        st.session_state.steps = None
        st.session_state.highlight = ()
        st.session_state.status = "Finished. Reset or load new values to try again."
        return False


def draw_chart(container):
    values = st.session_state["values"]
    highlighted = set(st.session_state.highlight)
    fig, ax = plt.subplots(figsize=(12, 4))
    colors = ["#f59e0b" if i in highlighted else "#22c55e" if st.session_state.status.startswith("Finished") else "#64748b" for i in range(len(values))]
    ax.bar(range(len(values)), values, color=colors)
    ax.set_xlabel("Array index")
    ax.set_ylabel("Value")
    ax.set_title("Sorting visualization")
    ax.set_xticks(range(len(values)))
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()
    container.pyplot(fig, use_container_width=True)
    plt.close(fig)


initialize()
st.title("🔢 Sorting Visualizer")
st.caption("Watch how Bubble Sort, Selection Sort, and Insertion Sort compare and rearrange values.")

left, middle, right = st.columns([1, 2, 1])
with left:
    selected = st.selectbox("Algorithm", list(ALGORITHMS), index=list(ALGORITHMS).index(st.session_state.algorithm))
    if selected != st.session_state.algorithm:
        st.session_state.algorithm = selected
        reset_steps()
with middle:
    entered = st.text_input("Enter up to 30 comma-separated integers", value=", ".join(map(str, st.session_state["values"])))
with right:
    st.write(" ")
    if st.button("Load values", use_container_width=True):
        try:
            parsed = [int(part.strip()) for part in entered.split(",") if part.strip()]
            if not parsed or len(parsed) > 30:
                raise ValueError("Enter between 1 and 30 integers.")
            st.session_state["values"] = parsed
            reset_steps()
        except ValueError as error:
            st.error(str(error))

if st.button("🎲 Randomize values"):
    st.session_state["values"] = [random.randint(10, 100) for _ in range(24)]
    reset_steps()

chart_area = st.empty()
draw_chart(chart_area)
st.info(st.session_state.status)
st.caption("Gray: unsorted  |  Orange: current comparison  |  Green: sorted")

c1, c2, c3 = st.columns(3)
with c1:
    if st.button("▶ Start animation", use_container_width=True):
        prepare_steps()
        for _ in range(10000):
            if not advance():
                break
            draw_chart(chart_area)
            time.sleep(0.18)
        st.rerun()
with c2:
    if st.button("⏭ Next step", use_container_width=True):
        advance()
        st.rerun()
with c3:
    if st.button("↺ Reset", use_container_width=True):
        reset_steps()
        st.rerun()
