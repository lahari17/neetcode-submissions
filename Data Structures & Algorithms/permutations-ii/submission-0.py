class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)

        used = [False] * n
        path = []
        unique = set()

        def backtrack():
            if len(path) == n:
                unique.add(tuple(path))
                return

            for i in range(n):
                if used[i]:
                    continue

                used[i] = True
                path.append(nums[i])

                backtrack()
                path.pop()
                used[i] = False

        backtrack()

        return [list(p) for p in unique]


        