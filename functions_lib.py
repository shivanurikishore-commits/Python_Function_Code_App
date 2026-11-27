from typing import Any, Callable


def _parse_numbers(text: str, number_type: Callable[[str], Any] = int) -> list[Any]:
    """Converts user text into a list of numbers.

    The function first replaces commas with spaces, then uses split() to break
    the text into small values. A list comprehension converts each value into
    the required number type, such as int or float.
    """
    cleaned = text.replace(",", " ")
    return [number_type(item) for item in cleaned.split()]


def cube_of_number(numbers: str) -> list[int]:
    """Finds the cube of every number in the input text.

    The input is a string like "2 3 4". The helper function converts it into
    a list of integers. Then a list comprehension uses the exponent operator
    ** to calculate num ** 3 for each number and returns the new list.
    """
    return [num ** 3 for num in _parse_numbers(numbers, int)]


def exception_handling(num2: int) -> str | float:
    """Divides 10 by the entered number using exception handling.

    The try block runs the division. If the user enters 0, Python raises a
    ZeroDivisionError, and the except block returns a friendly message instead
    of letting the program crash.
    """
    try:
        return 10 / num2
    except ZeroDivisionError:
        return "Cannot divide by zero"


def square_of_list(numbers: str) -> list[int]:
    """Finds the square of every number in the input text.

    The input text is converted into a list of integers. A list comprehension
    then loops through each number and uses num ** 2 to build a new list of
    squared values.
    """
    return [num ** 2 for num in _parse_numbers(numbers, int)]


def temperature_to_fahrenheit(temperatures: str) -> list[float]:
    """Converts Celsius temperatures into Fahrenheit temperatures.

    The input can contain many Celsius values. The function converts them into
    floats, then uses the formula (9 / 5) * temp + 32 inside a list
    comprehension. round(..., 2) keeps each answer to two decimal places.
    """
    return [round((9 / 5) * temp + 32, 2) for temp in _parse_numbers(temperatures, float)]


def grade_calculator(marks: int) -> str:
    """Returns a grade based on the entered marks.

    The function uses an if, elif, and return chain. Python checks each
    condition from top to bottom, so higher marks are checked first. If marks
    are outside 0 to 100, the function returns "Invalid Marks!".
    """
    if marks < 0 or marks > 100:
        return "Invalid Marks!"
    if marks >= 90:
        return "Grade: A+"
    if marks >= 80:
        return "Grade: A"
    if marks >= 70:
        return "Grade: B"
    if marks >= 60:
        return "Grade: C"
    if marks >= 50:
        return "Grade: D"
    return "Grade: Fail"


def largest_number_list(numbers: str) -> int:
    """Finds the largest number from a list of entered numbers.

    The input text is converted into a list of integers. The first value is
    stored as the current largest number. A for loop then compares every value
    with the current largest and updates it when a bigger value is found.
    """
    values = _parse_numbers(numbers, int)
    if not values:
        raise ValueError("Please enter at least one number.")
    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest


def leap_year(year: int) -> str:
    """Checks whether the entered year is a leap year.

    The function uses the modulo operator % to test divisibility. It follows
    the leap-year rules in order: divisible by 400 means leap year, divisible
    by 100 means not leap year, and divisible by 4 means leap year.
    """
    if year % 400 == 0:
        return "Leap Year"
    if year % 100 == 0:
        return "Not a Leap Year"
    if year % 4 == 0:
        return "Leap Year"
    return "Not a Leap Year"


def voting_eligibility(age: int) -> str:
    """Checks whether a person is eligible to vote.

    The function uses a simple if condition with comparison operators. If age
    is between 18 and 100, it returns eligible. Otherwise, an f-string is used
    to show how many years are left until age 18.
    """
    if age >= 18 and age <= 100:
        return "Eligible to Vote"
    return f"Not Eligible. Wait for {18 - age} more years."


def calculator(num1: float, num2: float, choice: int) -> str:
    """Performs a calculator operation based on the selected choice.

    The function receives two numbers and one operation choice. It uses if
    statements to decide which arithmetic operator to use: +, -, *, or /. For
    division, it checks num2 == 0 first to avoid division by zero.
    """
    if choice == 1:
        return f"Result: {num1 + num2:g}"
    if choice == 2:
        return f"Result: {num1 - num2:g}"
    if choice == 3:
        return f"Result: {num1 * num2:g}"
    if choice == 4:
        if num2 == 0:
            return "Cannot divide by zero."
        return f"Result: {num1 / num2:g}"
    return "Invalid choice."


def max_of_three_numbers(num1: float, num2: float, num3: float) -> float:
    """Finds the largest number among three numbers.

    The function compares the three parameters using if and elif conditions.
    It returns num1 if num1 is bigger than both others, returns num2 if num2 is
    bigger than both others, otherwise it returns num3.
    """
    if num1 >= num2 and num1 >= num3:
        return num1
    if num2 >= num1 and num2 >= num3:
        return num2
    return num3


def multiplication_table(number: int) -> str:
    """Creates the multiplication table for a number from 1 to 10.

    The function uses range(1, 11) to generate numbers 1 through 10. A
    generator expression creates each table line, and join() combines all
    lines into one multi-line string.
    """
    return "\n".join(f"{number} X {i} = {number * i}" for i in range(1, 11))


def sum_of_digits(number: int) -> int:
    """Adds all digits of the entered number.

    The function uses abs() so negative numbers are handled as positive. Inside
    a while loop, number % 10 gets the last digit and number //= 10 removes the
    last digit. The loop continues until no digits are left.
    """
    number = abs(number)
    total = 0
    while number > 0:
        digit = number % 10
        total += digit
        number //= 10
    return total


def factorial(num: int) -> int:
    """Calculates the factorial of the entered number.

    The function first rejects negative numbers with a ValueError. Then it
    starts fact at 1 and uses a for loop with range(1, num + 1) to multiply all
    numbers from 1 up to num.
    """
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    return fact


def fibonacci(n: int) -> str:
    """Creates the first n Fibonacci sequence values.

    The function starts with a = 0 and b = 1. A for loop adds the current value
    to a list, calculates the next value using c = a + b, and then updates a
    and b. Finally, join() returns the sequence as text.
    """
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")
    a = 0
    b = 1
    values = []
    for _ in range(n):
        values.append(str(a))
        c = a + b
        a = b
        b = c
    return " ".join(values)


def palindrome_number(number: int) -> str:
    """Checks whether a number is a palindrome number.

    The function reverses the number manually using a while loop. number % 10
    gets the last digit, reverse * 10 + digit builds the reversed number, and
    number //= 10 removes the last digit. Then it compares original and reverse.
    """
    original = abs(number)
    num = original
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10
    if original == reverse:
        return f"Palindrome Number {reverse}"
    return f"Not a Palindrome Number {reverse}"


def palindrome_string(text: str) -> str:
    """Checks whether the entered text is a palindrome string.

    The function builds a reversed string using a for loop. Each character is
    placed before the current reverse value. After the loop, the original text
    and reversed text are compared with ==.
    """
    reverse = ""
    for char in text:
        reverse = char + reverse
    if text == reverse:
        return f"Palindrome String {reverse}"
    return f"Not a Palindrome String {reverse}"


def prime_number(num: int) -> str:
    """Checks whether the entered number is prime.

    Numbers less than or equal to 1 are not prime. For other numbers, a for
    loop checks divisibility from 2 to num // 2. If any value divides the
    number exactly using %, the function returns not prime.
    """
    if num <= 1:
        return "Not a Prime Number"
    for i in range(2, (num // 2) + 1):
        if num % i == 0:
            return "Not a Prime Number"
    return "Prime Number"


FUNCTION_REGISTRY = [
    {"name": "cube_of_number", "category": "Advanced Programs", "func": cube_of_number, "example": {"numbers": "2 3 4"}, "example_output": "Cube of each number: [8, 27, 64]"},
    {"name": "exception_handling", "category": "Advanced Programs", "func": exception_handling, "example": {"num2": "0"}, "example_output": "Cannot divide by zero"},
    {"name": "square_of_list", "category": "Advanced Programs", "func": square_of_list, "example": {"numbers": "2 3 4"}, "example_output": "Square of each number: [4, 9, 16]"},
    {"name": "temperature_to_fahrenheit", "category": "Advanced Programs", "func": temperature_to_fahrenheit, "example": {"temperatures": "0 25 100"}, "example_output": "Fahrenheit Temperatures: [32.0, 77.0, 212.0]"},
    {"name": "grade_calculator", "category": "Decision Making Programs", "func": grade_calculator, "example": {"marks": "85"}, "example_output": "Grade: A"},
    {"name": "largest_number_list", "category": "Decision Making Programs", "func": largest_number_list, "example": {"numbers": "10 25 7"}, "example_output": "Largest number is: 25"},
    {"name": "leap_year", "category": "Decision Making Programs", "func": leap_year, "example": {"year": "2024"}, "example_output": "Leap Year"},
    {"name": "voting_eligibility", "category": "Decision Making Programs", "func": voting_eligibility, "example": {"age": "15"}, "example_output": "Not Eligible. Wait for 3 more years."},
    {"name": "calculator", "category": "Function Programs", "func": calculator, "example": {"num1": "10", "num2": "5", "choice": "1"}, "example_output": "Result: 15"},
    {"name": "max_of_three_numbers", "category": "Function Programs", "func": max_of_three_numbers, "example": {"num1": "4", "num2": "9", "num3": "6"}, "example_output": "Largest number is: 9"},
    {"name": "multiplication_table", "category": "Function Programs", "func": multiplication_table, "example": {"number": "5"}, "example_output": "5 X 1 = 5\n5 X 2 = 10\n... up to 5 X 10 = 50"},
    {"name": "sum_of_digits", "category": "Function Programs", "func": sum_of_digits, "example": {"number": "123"}, "example_output": "Sum of digits is: 6"},
    {"name": "factorial", "category": "Loop Programs", "func": factorial, "example": {"num": "5"}, "example_output": "Factorial is: 120"},
    {"name": "fibonacci", "category": "Loop Programs", "func": fibonacci, "example": {"n": "6"}, "example_output": "0 1 1 2 3 5"},
    {"name": "palindrome_number", "category": "Loop Programs", "func": palindrome_number, "example": {"number": "121"}, "example_output": "Palindrome Number 121"},
    {"name": "palindrome_string", "category": "Loop Programs", "func": palindrome_string, "example": {"text": "madam"}, "example_output": "Palindrome String madam"},
    {"name": "prime_number", "category": "Loop Programs", "func": prime_number, "example": {"num": "7"}, "example_output": "Prime Number"},
]
