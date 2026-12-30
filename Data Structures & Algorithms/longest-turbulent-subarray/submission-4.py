class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        l = 0
        maxlength = 1

        for r in range(1, len(arr)):
            if arr[r] == arr[r - 1]:
                l = r

            elif r >= 2 and (
                arr[r-2] < arr[r-1] < arr[r] or
                arr[r-2] > arr[r-1] > arr[r]
            ):
                l = r - 1

            maxlength = max(maxlength, r - l + 1)

        return maxlength