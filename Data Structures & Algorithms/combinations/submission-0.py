class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        path = []

        def dfs(num):
            if num>n:
                if len(path) == k:
                    result.append(path.copy())
                return

            path.append(num)
            dfs(num+1)

            path.pop()

            dfs(num+1)
        dfs(1)
        return result