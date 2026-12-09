import random


def drill_multiply_by_5() -> None:
    n = random.randint(12, 98)
    ans = n * 5
    print(f"\n[Hack Drill: Multiply by 5] What is {n} * 5?")
    user = input("Your answer (or 'hint'): ").strip().lower()
    if user == "hint":
        print(f"Hint: Half of {n} is {n / 2:g}. Add a zero at the end -> {ans}.")
        user = input("Your answer: ").strip().lower()
    print("Spot on!" if user == str(ans) else f"Answer: {ans} (half of {n} = {n / 2:g}, times 10 = {ans}).")


def drill_square_ends_5() -> None:
    tens = random.randint(1, 9)
    n = tens * 10 + 5
    ans = n * n
    print(f"\n[Hack Drill: Square Ending in 5] What is {n}^2?")
    user = input("Your answer (or 'hint'): ").strip().lower()
    if user == "hint":
        print(f"Hint: Multiply {tens} * {tens + 1} = {tens * (tens + 1)}, then put 25 at the end.")
        user = input("Your answer: ").strip().lower()
    print("Nice work!" if user == str(ans) else f"Answer: {ans} ({tens} * {tens + 1} = {tens * (tens + 1)}, followed by 25).")


def drill_next_in_sequence() -> None:
    start = random.randint(1, 15)
    step = random.randint(2, 9)
    terms = [start + step * i for i in range(4)]
    ans = start + step * 4
    print(f"\n[Pattern Drill] Next number in: {terms[0]}, {terms[1]}, {terms[2]}, {terms[3]}, ...")
    user = input("Your answer (or 'hint'): ").strip().lower()
    if user == "hint":
        print(f"Hint: Each step adds {step}.")
        user = input("Your answer: ").strip().lower()
    print("Got it!" if user == str(ans) else f"Answer: {ans} (adding {step} to {terms[-1]}).")


def main() -> None:
    drills = [drill_multiply_by_5, drill_square_ends_5, drill_next_in_sequence]
    while True:
        print("\n--- Quick Math Drills ---")
        print("1. Multiply by 5 hack")
        print("2. Square ending in 5 hack")
        print("3. Next number in sequence")
        print("r. Random drill")
        print("q. Back / Quit")

        choice = input("Pick an option: ").strip().lower()
        if choice == "q":
            break
        if choice == "r":
            random.choice(drills)()
        elif choice in {"1", "2", "3"}:
            drills[int(choice) - 1]()
        else:
            print("Choose 1, 2, 3, 'r', or 'q'.")


if __name__ == "__main__":
    main()