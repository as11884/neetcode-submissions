class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        L = 1
        R = len(nums) - 1

        while L <= R:
            while nums[L] == nums[L - 1]:
                nums[L] = nums[R]
                nums[R] = nums[L - 1]
                R -=1
                
                if R < L:
                    return L
            
            if nums[L - 1] > nums[L]:
                temp = nums[L]
                nums[L] = nums[L - 1]
                nums[L - 1] = temp
                L -= 1
                continue
                 
            L += 1
        return R + 1
