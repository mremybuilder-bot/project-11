def count_digits(num: int) -> int:
    """
    Counts the number of digits in an integer.
    Handles negative numbers by ignoring the sign.
    """
    num = abs(num)
    if num == 0:
        return 1
    return len(str(num))
def main():
    try:
        user_input = input("Enter an integer: ").strip()
        if not user_input.lstrip('-').isdigit():
            print("Invalid input. Please enter a valid integer.")
            return
        number = int(user_input)
        total_digits = count_digits(number)
        print(f"The number {number} has {total_digits} digit(s).")
    except Exception as e:
        print(f"An error occurred: {e}")
if __name__ == "__main__":
    main()