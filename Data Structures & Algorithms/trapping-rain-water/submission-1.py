class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        area = 0
        temparea = 0 
        for r in range(1, len(height)):
            if height[r] >= height[l]:
                area += temparea
                temparea = 0
                l = r
            else:
                temparea += (height[l] - height[r]) * 1
        
        # Process remaining heights from right to left up to the highest peak found at l
        temparea = 0
        peak = l
        r = len(height) - 1
        for i in range(len(height) - 2, peak - 1, -1):
            if height[i] >= height[r]:
                area += temparea
                temparea = 0
                r = i
            else:
                temparea += (height[r] - height[i]) * 1
                
        return area