class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left , right = 0, len(heights) -1
        max_amt = 0
        while left <= right:
            curr_amt = min(heights[left], heights[right]) * (right-left)
            max_amt = max(max_amt, curr_amt)
            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1
        return max_amt