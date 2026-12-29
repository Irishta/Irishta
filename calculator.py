def main():
    print("Simple Calculator")

    while True:
        operation = input("\nChoose +, -, *, /, or q to quit: ").strip().lower()

        if operation == "q":
            break

        if operation not in {"+", "-", "*", "/"}:
            print("Please choose a valid operation.")
            continue

        try:
            first = float(input("First number: "))
            second = float(input("Second number: "))
        except ValueError:
            print("Please enter valid numbers, such as 8 or 2.5.")
            continue

        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        else:
            if second == 0:
                print("Cannot divide by zero.")
                continue
            result = first / second

        print(f"{first:g} {operation} {second:g} = {result:g}")


if __name__ == "__main__":
    main()
