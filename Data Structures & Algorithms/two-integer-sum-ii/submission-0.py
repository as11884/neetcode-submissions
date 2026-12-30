class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L = 0
        R = len(numbers) - 1

        while L < R:
            s = numbers[L] + numbers[R]
            if s > target:
                R = R - 1
            elif s < target:
                L = L + 1
            else:
                return [L+1, R+1]

            
        