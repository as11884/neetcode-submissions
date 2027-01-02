class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = []
        tempsum = 0
        for num in nums:
            tempsum += num
            self.prefix.append(tempsum)
        

    def sumRange(self, left: int, right: int) -> int:
        leftsum = self.prefix[left - 1] if left > 0 else 0
        return self.prefix[right] - leftsum

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)