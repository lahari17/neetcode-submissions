class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start):
            if len(path) == k:
                result.append(path.copy())
                return

            remaining = k - len(path)

            max_candidate = n - remaining + 1

            for num in range(start, max_candidate+1):
                path.append(num)

                backtrack(num+1)
                path.pop()

        backtrack(1)
        return result