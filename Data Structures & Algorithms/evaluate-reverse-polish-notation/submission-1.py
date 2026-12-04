class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+", "-", "*", "/"}

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
                continue

            b = stack.pop()
            a = stack.pop()

            if token == "+":
                result = a+b
            elif token == "-":
                result = a-b
            elif token == "*":
                result = a*b
            else:
                quotient = abs(a)//abs(b)

                if (a<0)!= (b<0):
                    quotient = -quotient
                result  = quotient

            stack.append(result)

        return stack[-1]




