class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        number= 0
        operator = "+"

        def divide(a,b):
            quotient = abs(a)//abs(b)
            if (a < 0)!= (b<0):
                return -quotient

            return quotient

        for char in s + "+":
            if char == " ":
                continue
            if char.isdigit():
                number = number*10 + int(char)
                continue
            if operator == "+":
                stack.append(number)
            elif operator == "-":
                stack.append(-number)
            elif operator == "*":
                stack.append(stack.pop()*number)
            elif operator == "/":
                previous = stack.pop()
                stack.append(divide(previous, number))
            operator = char
            number = 0
        return sum(stack)