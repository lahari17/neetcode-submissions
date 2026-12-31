import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        target = len(nums) - k
        left, right = 0, len(nums)-1

        while left<=right:
            pivot_index = random.randint(left, right)
            nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
            
            pivot = nums[right]
            store_index = left

            for i in range(left, right):
                if nums[i] < pivot:
                    nums[store_index], nums[i] = (nums[i], nums[store_index])
                
                    store_index +=1

            nums[store_index], nums[right] = (
                nums[right], nums[store_index]
            )

            if store_index == target:
                return nums[store_index]

            if store_index<target:
                left = store_index+1
            else:
                right = store_index - 1



        