class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stk = [-1]
        max_area = 0
        
        for i in range(len(heights)):
            while stk[-1] != -1 and heights[i] <= heights[stk[-1]]:
                height = heights[stk.pop()]
                width = i - stk[-1] -1
                max_area = max(max_area, height*width)
            stk.append(i)
        
        while stk[-1] != -1:
                height = heights[stk.pop()]
                width = len(heights) - stk[-1] -1
                max_area = max(max_area, height*width)

        return max_area
