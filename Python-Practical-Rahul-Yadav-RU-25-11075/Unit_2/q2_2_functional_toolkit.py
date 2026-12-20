# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 2
# Question: 2.2

"""Functional Data Pipeline & Recursive Toolkit"""

operations_count = 0  # global scope tracker


def track():
    global operations_count
    operations_count += 1


# ---- (a) recursion ----
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---- (b) arguments & scope ----
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"  # local variable
    return local_msg


def scope_demo():
    x = "local x"
    print("  Inside function:", x)
    print("  Global operations_count:", operations_count)


# ---- (c) pipeline ----
def pipeline(data, discount=10):
    positives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, positives))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), positives))
    squared = list(map(lambda x: x ** 2, evens))
    return positives, evens, discounted, squared


def read_list():
    return [float(x) if "." in x else int(x) for x in input("Enter numbers (space separated): ").split()]


def main():
    while True:
        print("\n1. Recursive functions  2. Arguments & scope  3. Data pipeline  0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = int(input("n for Fibonacci/Factorial: "))
                print("Fibonacci sequence:", [fibonacci(i) for i in range(n)])
                print(f"{n}! =", factorial(n))
                lst = sorted(read_list())
                print("Sorted list:", lst, "| Sum:", list_sum(lst))
                t = int(input("Search target: "))
                print("Index found at:", binary_search(lst, t))
            elif ch == "2":
                print(greet("Asha"))
                print(greet("Ravi", "Namaste"))
                print(greet(name="Mina", punctuation="."))
                scope_demo()
            elif ch == "3":
                pos, ev, disc, sq = pipeline(read_list())
                print("Non-negative:", pos)
                print("Evens:", ev)
                print("10% discounted:", disc)
                print("Squares of evens:", sq)
            elif ch == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input, try again.")
    print("Total recursive/function operations executed:", operations_count)


if __name__ == "__main__":
    main()
