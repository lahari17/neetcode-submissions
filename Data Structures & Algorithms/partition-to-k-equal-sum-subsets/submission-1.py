class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)

        if total%k!=0:
            return False

        target = total//k
        
        nums.sort(reverse = True)

        if nums[0] > target:
            return False

        buckets = [0] *k
        n = len(nums)

        def backtrack(index):
            if index == n:
                return True

            num = nums[index]
            seen = set()
            for j in range(k):
                if buckets[j] in seen:
                    continue

                if buckets[j] + num>target:
                    continue

                seen.add(buckets[j])

                buckets[j] +=num

                if backtrack(index+1):
                    return True

                buckets[j] -= num

            return False
        return backtrack(0) 

        