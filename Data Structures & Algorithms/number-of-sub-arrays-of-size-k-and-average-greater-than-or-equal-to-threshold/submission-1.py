
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        window_sum = 0
        l = 0
        num = 0
        target = k * threshold
        for r in range(len(arr)):
            window_sum += arr[r]
            if r - l + 1 > k:
                window_sum -= arr[l]
                l += 1
            if r - l + 1 == k:
                if window_sum >= target:
                    num += 1
        return num