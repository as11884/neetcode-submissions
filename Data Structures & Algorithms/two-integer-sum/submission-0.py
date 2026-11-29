class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff not in store:
                if num not in store:
                    store[num] = i
            else:
                if store[diff] != i:
                    return [store[diff], i]
        
        return []
            