def Heapify(A, size, i):
    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < size and A[left] > A[largest]:
            largest = left
        if right < size and A[right] > A[largest]:
            largest = right
        if largest == i:
            return
        A[i], A[largest] = A[largest], A[i]
        i = largest


def Dominator(A):
    n = len(A)
    if n == 0:
        return None
    A = A.copy()
    for i in range(n // 2 - 1, -1, -1):
        Heapify(A, n, i)
    for i in range(n - 1, 0, -1):
        A[0], A[i] = A[i], A[0]
        Heapify(A, i, 0)
    count = 1
    for i in range(1, n):
        if A[i] == A[i - 1]:
            count = count + 1
        else:
            if count > n // 2:
                return A[i - 1]
            count = 1
    if count > n // 2:
        return A[n - 1]
    return None


def get_user_input():
    try:
        print("Dominator Problem")
        print("-----------------")
        values = input("Enter Array A: ").strip()
        if values == "":
            return []
        return list(map(int, values.split()))
    except ValueError:
        print("Invalid input! Please enter integers.")


def main():
    A = get_user_input()
    if A is None:
        return
    result = Dominator(A)
    print("Original Array:", A)
    if result is None:
        print("No Dominator Found")
    else:
        print("Dominator:", result)


# ============================================================
# GUI
# Everything above this line is the console program, unchanged.
# ============================================================

import tkinter as tk

ROSE_BG = "#FFF1F5"
ROSE_HEADER = "#F9D6E2"
ROSE_CARD = "#FFFFFF"
ROSE_PANEL = "#FFF6F9"
ROSE_BORDER = "#F0BFD2"
ROSE_BUTTON = "#D9527E"
ROSE_BUTTON_ACTIVE = "#C23F68"
ROSE_TITLE = "#8E2C52"
ROSE_TEXT = "#4A2F3A"
ROSE_MUTED = "#9A7684"
ROSE_ERROR = "#B03060"


def parse_array(text):
    text = text.strip()
    if text == "":
        return []
    return [int(part) for part in text.split()]


class DominatorApp:
    def __init__(self, root):
        self.root = root
        root.title("Dominator")
        root.configure(bg=ROSE_BG)
        root.geometry("660x520")
        root.minsize(600, 500)

        header = tk.Frame(root, bg=ROSE_HEADER)
        header.pack(fill="x")
        tk.Label(header, text="Dominator",
                 bg=ROSE_HEADER, fg=ROSE_TITLE,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w", padx=26, pady=(18, 2))
        tk.Label(header, text="Iterative Heapify  ·  O(n log n) time  ·  O(1) stack",
                 bg=ROSE_HEADER, fg=ROSE_MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", padx=26, pady=(0, 18))

        tk.Label(root, text="A dominator appears more than n / 2 times.  Example:  1 2 2 2 3 2 4",
                 bg=ROSE_BG, fg=ROSE_MUTED, font=("Segoe UI", 9)).pack(side="bottom", pady=(0, 14))

        card = tk.Frame(root, bg=ROSE_CARD,
                        highlightbackground=ROSE_BORDER, highlightthickness=1)
        card.pack(fill="both", expand=True, padx=26, pady=20)

        self.entry_a = self.add_field(card, "Array A  (space separated)", "1 2 2 2 3 2 4")

        tk.Button(card, text="Find the dominator", command=self.find,
                  bg=ROSE_BUTTON, fg="white",
                  activebackground=ROSE_BUTTON_ACTIVE, activeforeground="white",
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  cursor="hand2", padx=18, pady=9).pack(anchor="w", padx=24, pady=(18, 18))

        panel = tk.Frame(card, bg=ROSE_PANEL,
                         highlightbackground=ROSE_BORDER, highlightthickness=1)
        panel.pack(fill="both", expand=True, padx=24, pady=(0, 18))

        self.result = tk.Label(panel, text="The answer appears here",
                               bg=ROSE_PANEL, fg=ROSE_MUTED,
                               font=("Segoe UI", 15, "bold"), anchor="w",
                               justify="left", wraplength=540)
        self.result.pack(anchor="w", padx=18, pady=(16, 6))

        self.detail = tk.Label(panel, text="", bg=ROSE_PANEL, fg=ROSE_MUTED,
                               font=("Segoe UI", 10), anchor="w",
                               justify="left", wraplength=540)
        self.detail.pack(anchor="w", padx=18, pady=(0, 16))

        root.bind("<Return>", lambda event: self.find())

    def add_field(self, parent, label, example):
        tk.Label(parent, text=label, bg=ROSE_CARD, fg=ROSE_TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=24, pady=(20, 4))
        entry = tk.Entry(parent, bg="white", fg=ROSE_TEXT, relief="flat",
                         font=("Segoe UI", 12), insertbackground=ROSE_TITLE,
                         highlightthickness=1, highlightbackground=ROSE_BORDER,
                         highlightcolor=ROSE_BUTTON)
        entry.pack(fill="x", padx=24, ipady=6)
        entry.insert(0, example)
        return entry

    def show(self, text, detail, error=False):
        self.result.config(text=text, fg=ROSE_ERROR if error else ROSE_TITLE)
        self.detail.config(text=detail)

    def find(self):
        try:
            A = parse_array(self.entry_a.get())
        except ValueError:
            self.show("Please enter whole numbers.",
                      "The array must be whole numbers, separated by spaces.", True)
            return

        result = Dominator(A)
        n = len(A)

        if result is None:
            self.show("No dominator found.",
                      "No value appears more than " + str(n // 2) + " times in " + str(A) + ".")
        else:
            times = A.count(result)
            self.show("The dominator is " + str(result),
                      str(result) + " appears " + str(times) + " times out of " + str(n)
                      + "\nSorted: " + str(sorted(A)))


def launch_gui():
    root = tk.Tk()
    DominatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
