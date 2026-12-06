class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        arr = asteroids[:]
        i = 0

        while i<len(arr)-1:
            left = arr[i]
            right = arr[i+1]

            if left>0 and right<0:
                if left>-right:
                    arr.pop(i+1)
                elif left<-right:
                    arr.pop(i)
                else:
                    arr.pop(i+1)
                    arr.pop(i)
                i = max(0, i-1)
            else:
                i = i+1
        return arr
        