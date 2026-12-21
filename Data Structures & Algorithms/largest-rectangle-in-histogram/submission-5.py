class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        largest = 0
        stack = []
        heights = [0] + heights + [0]
        for i in range(len(heights)):
            while stack and heights[i] <= heights[stack[-1]]:
                last = stack.pop()
                if stack:
                    largest = max(largest, heights[last] * (i - stack[-1] - 1))
            stack.append(i)                
        return largest