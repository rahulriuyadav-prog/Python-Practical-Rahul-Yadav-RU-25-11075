# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 1
# Question: 1.1

"""Menu-Driven Number Theory & Pattern Suite"""
from math import gcd


def read_int(prompt, minimum=1):
    """Read an int with explicit casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            n = int(raw)  # explicit type casting
        except ValueError:
            print("  Invalid number, try again.")
            continue
        if n < minimum:
            print(f"  Enter a number >= {minimum}.")
            continue
        return n


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = read_int("Enter a number (>=2): ", 2)
    f = prime_factors(n)
    print(f"Prime factors of {n}: {f}")
    print(f"{n} is {'a prime' if len(f) == 1 else 'not a prime'} number.")


def option_arm_pal():
    n = read_int("Enter a number: ", 0)
    digits = str(n)
    arm = sum(int(d) ** len(digits) for d in digits) == n
    pal = digits == digits[::-1]
    print(f"{n} is {'an' if arm else 'not an'} Armstrong number.")
    print(f"{n} is {'a' if pal else 'not a'} Palindrome.")


def option_gcd_lcm():
    a = read_int("First number: ")
    b = read_int("Second number: ")
    g = gcd(a, b)
    # LCM computed using operators: (a * b) // gcd
    print(f"GCD = {g}, LCM = {(a * b) // g}")


def option_pyramid():
    rows = read_int("Number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def option_future():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== MENU =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. (Coming soon)")
        print("0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            option_prime()
        elif choice == "2":
            option_arm_pal()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            option_future()
            print("Not implemented yet.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please re-enter.")
            continue


if __name__ == "__main__":
    main()
