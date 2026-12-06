class Solution:
    def calculate(self, s: str) -> int:
        total = 0
        last_term = 0
        number = 0
        operator = "+"

        def divide(a, b):
            q = abs(a) // abs(b)
            return -q if (a < 0) != (b < 0) else q

        for char in s + "+":
            if char == " ":
                continue

            if char.isdigit():
                number = number * 10 + int(char)
                continue

            if operator == "+":
                total += last_term
                last_term = number

            elif operator == "-":
                total += last_term
                last_term = -number

            elif operator == "*":
                last_term *= number

            else:
                last_term = divide(last_term, number)

            number = 0
            operator = char

        return total + last_term