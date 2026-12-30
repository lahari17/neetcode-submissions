class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        unique = set()
        path = []
        n = len(nums)

        def dfs(i):
            if i == n:
                unique.add(tuple(path))
                return

            path.append(nums[i])
            dfs(i+1)

            path.pop()
            dfs(i+1)
        dfs(0)
        return [list(subset) for subset in unique]
