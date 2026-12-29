class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        length = float('inf')
        L = 0
        s = 0
        for i in range(len(nums)):
            s += nums[i]
            while s >= target:
                length = min(length, i - L + 1)
                s-= nums[L]
                L += 1
        
        return length if length != float('inf') else 0
        