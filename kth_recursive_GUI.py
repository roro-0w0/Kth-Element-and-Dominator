def array_length(arr):
    count = 0
    for item in arr:
        count += 1
    return count


def to_integer(s):
    num = 0
    sign = 1
    i = 0

    if s[0] == '-':
        sign = -1
        i = 1

    while i < array_length(s):
        num = num * 10 + (ord(s[i]) - ord('0'))
        i += 1

    return num * sign


def read_array():
    s = input()
    arr = []
    num = ""
    i = 0

    while i < array_length(s):
        if s[i] != ' ':
            num += s[i]
        else:
            if num != "":
                arr.append(to_integer(num))
                num = ""
        i += 1

    if num != "":
        arr.append(to_integer(num))

    return arr


def find_kth(A, B, k):
    m = array_length(A)
    n = array_length(B)

    if k < 1 or k > m + n:
        return None

    if m > n:
        temp = A
        A = B
        B = temp

        temp = m
        m = n
        n = temp

    low = k - n

    if low < 0:
        low = 0

    high = k

    if high > m:
        high = m

    return search_cut(A, B, m, n, k, low, high)


def search_cut(A, B, m, n, k, low, high):
    if low > high:
        return None

    i = (low + high) // 2
    j = k - i

    if i == 0:
        leftA = float('-inf')
    else:
        leftA = A[i - 1]

    if i == m:
        rightA = float('inf')
    else:
        rightA = A[i]

    if j == 0:
        leftB = float('-inf')
    else:
        leftB = B[j - 1]

    if j == n:
        rightB = float('inf')
    else:
        rightB = B[j]

    if leftA <= rightB and leftB <= rightA:
        if leftA > leftB:
            return leftA
        else:
            return leftB

    if leftA > rightB:
        return search_cut(A, B, m, n, k, low, i - 1)

    return search_cut(A, B, m, n, k, i + 1, high)


    return None


def get_user_input():
    print("K-th Element of Two Sorted Arrays")
    print("---------------------------------")

    print("Enter Array A:")
    A = read_array()

    print("Enter Array B:")
    B = read_array()

    print("Enter K:")
    k = to_integer(input())

    return A, B, k


def main():
    A, B, k = get_user_input()

    print("Array A:", A)
    print("Array B:", B)
    print("K:", k)

    result = find_kth(A, B, k)

    if result is None:
        print("Invalid K or no valid result.")
    else:
        print("K-th Smallest Element:", result)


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


class KthApp:
    def __init__(self, root):
        self.root = root
        root.title("K-th Element of Two Sorted Arrays")
        root.configure(bg=ROSE_BG)
        root.geometry("660x640")
        root.minsize(600, 620)

        header = tk.Frame(root, bg=ROSE_HEADER)
        header.pack(fill="x")
        tk.Label(header, text="K-th Element of Two Sorted Arrays",
                 bg=ROSE_HEADER, fg=ROSE_TITLE,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w", padx=26, pady=(18, 2))
        tk.Label(header, text="Recursive solution  |  O(log(min(m, n))) time  |  O(log(min(m, n))) stack",
                 bg=ROSE_HEADER, fg=ROSE_MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", padx=26, pady=(0, 18))

        tk.Label(root, text="Both arrays must already be sorted.  Example:  A = 1 3 5 ,  B = 2 4 6 ,  K = 5",
                 bg=ROSE_BG, fg=ROSE_MUTED, font=("Segoe UI", 9)).pack(side="bottom", pady=(0, 14))

        card = tk.Frame(root, bg=ROSE_CARD,
                        highlightbackground=ROSE_BORDER, highlightthickness=1)
        card.pack(fill="both", expand=True, padx=26, pady=20)

        self.entry_a = self.add_field(card, "Array A  (sorted, space separated)", "1 3 5", True)
        self.entry_b = self.add_field(card, "Array B  (sorted, space separated)", "2 4 6", True)
        self.entry_k = self.add_field(card, "K", "5", False)

        tk.Button(card, text="Find the K-th element", command=self.find,
                  bg=ROSE_BUTTON, fg="white",
                  activebackground=ROSE_BUTTON_ACTIVE, activeforeground="white",
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  cursor="hand2", padx=18, pady=9).pack(anchor="w", padx=24, pady=(16, 18))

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

    def add_field(self, parent, label, example, wide):
        tk.Label(parent, text=label, bg=ROSE_CARD, fg=ROSE_TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=24, pady=(18, 4))
        entry = tk.Entry(parent, bg="white", fg=ROSE_TEXT, relief="flat",
                         font=("Segoe UI", 12), insertbackground=ROSE_TITLE,
                         highlightthickness=1, highlightbackground=ROSE_BORDER,
                         highlightcolor=ROSE_BUTTON)
        if wide:
            entry.pack(fill="x", padx=24, ipady=6)
        else:
            entry.configure(width=14)
            entry.pack(anchor="w", padx=24, ipady=6, ipadx=6)
        entry.insert(0, example)
        return entry

    def show(self, text, detail, error=False):
        self.result.config(text=text, fg=ROSE_ERROR if error else ROSE_TITLE)
        self.detail.config(text=detail)

    def find(self):
        try:
            A = parse_array(self.entry_a.get())
            B = parse_array(self.entry_b.get())
            k = int(self.entry_k.get().strip())
        except ValueError:
            self.show("Please enter whole numbers.",
                      "The arrays and K must be whole numbers, separated by spaces.", True)
            return

        result = find_kth(A, B, k)
        total = array_length(A) + array_length(B)

        if result is None:
            self.show("No valid result.",
                      "K must be between 1 and " + str(total) + ", and it was " + str(k) + ".")
        else:
            self.show("The K-th smallest element is " + str(result),
                      "A = " + str(A) + "   B = " + str(B) + "   K = " + str(k)
                      + "\nCombined and sorted: " + str(sorted(A + B)))


def launch_gui():
    root = tk.Tk()
    KthApp(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
