class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1

        maxArea = 0
        for i in range(len(heights)):

            minArea = min(heights[left] , heights[right]) * (right - left)


            maxArea = max(maxArea, minArea)

            if heights[left] < heights[right]:
                left += 1

            else:
                right -= 1

        return maxArea