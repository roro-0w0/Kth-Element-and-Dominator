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


if __name__ == "__main__":
    A, B, k = get_user_input()

    print("Array A:", A)
    print("Array B:", B)
    print("K:", k)

    result = find_kth(A, B, k)

    if result is None:
        print("Invalid K or no valid result.")
    else:
        print("K-th Smallest Element:", result)
