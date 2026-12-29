class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        n = len(nums)

        def dfs():
            if len(path) == n:
                if len(set(path))==n:
                    result.append(path.copy())
                return

            for num in nums:
                path.append(num)
                dfs()
                path.pop()

        dfs()
        return result