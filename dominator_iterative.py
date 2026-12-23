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


if __name__ == "__main__":
    main()
