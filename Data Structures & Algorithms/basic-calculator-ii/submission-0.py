class Solution:
    def calculate(self, s: str) -> int:
        tokens = []
        i = 0

        while i<len(s):
            if s[i] == " ":
                i+=1
                continue
            
            if s[i].isdigit():
                number = 0

                while i<len(s) and s[i].isdigit():
                    number = number * 10 + int(s[i])
                    i +=1

                tokens.append(number)
            else:
                tokens.append(s[i])
                i +=1

        def divide(a, b):
            q = abs(a)//abs(b)
            return -q if (a<0)!= (b<0) else q
        i = 1
        while i<len(tokens)-1:
            op = tokens[i]
            if op == "*" or op == "/":
                a = tokens[i-1]
                b = tokens[i+1]
                if op == "*":
                    value = a * b
                else:
                    value = divide(a, b)
                tokens[i-1:i+2] = [value]
            else:
                i+=2
        result = tokens[0]
        i=1
        while i<len(tokens):
            if tokens[i]=="+":
                result += tokens[i+1]
            else:
                result -= tokens[i+1]
            
            i+=2
        return result



        