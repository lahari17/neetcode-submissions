class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def is_valid(s):
            balance = 0

            for char in s:
                if char == "(":
                    balance +=1
                else:
                    balance -=1
                
                if balance<0:
                    return False

            return balance == 0
            
        def dfs():
            if len(path)==2*n:
                candidate = "".join(path)

                if is_valid(candidate):
                    result.append(candidate)
                
                return

            path.append("(")
            dfs()
            path.pop()

            path.append(")")
            dfs()
            path.pop()

        dfs()
        return result
        