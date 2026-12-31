class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        max_amount = 0
        while L < R:
            left_height = heights[L]
            right_height = heights[R]
            area = min(left_height, right_height) * (R-L)
            max_amount = max(max_amount, area)
            if left_height > right_height:
                R -= 1
            else:
                L += 1
        return max_amount

        