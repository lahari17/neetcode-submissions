class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        stack = []
        max_area = 0

        for i in range(n+1):
            current_height = heights[i] if i<n else 0

            while(stack and heights[stack[-1]]>current_height):
                height = heights[stack.pop()]
                left = stack[-1] if stack else -1
                width = i - left - 1
                area = height * width
                max_area = max(max_area, area)

            if i<n:
                stack.append(i)

        return max_area
        