class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxSum = nums[0]
        minSum = nums[0]
        curMax = 0
        curMin = 0
        total = 0

        for num in nums:
            # Regular Kadane
            curMax = max(curMax, 0) + num
            maxSum = max(maxSum, curMax)

            # Reverse Kadane
            curMin = min(curMin, 0) + num
            minSum = min(minSum, curMin)

            total += num

        if maxSum < 0:
            return maxSum

        return max(maxSum, total - minSum)
        
        
        