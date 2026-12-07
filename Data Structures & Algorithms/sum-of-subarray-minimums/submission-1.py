class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)

        stack = []
        total = 0

        for i in range(n+1):
            while (stack and (i==n or arr[stack[-1]]>=arr[i])):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i

                left_choices = mid -left
                right_choices = right - mid

                contribution = arr[mid] * left_choices * right_choices
                total = (total+contribution)%MOD
            if i<n:
                stack.append(i)
        return total
