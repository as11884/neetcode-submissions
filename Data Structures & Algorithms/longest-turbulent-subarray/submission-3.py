class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        l = 0
        maxlength = 0
        length = 0
        for r in range(len(arr)):
            if r == l:
                length = 1
                maxlength = max(maxlength, length)
                continue
            if r == l + 1:
                if arr[r] > arr[l]:
                    large = True
                    length = r - l + 1
                    maxlength = max(maxlength, length)
                    continue
                elif arr[r] == arr[l]:
                    l = r
                    length = 1
                    maxlength = max(maxlength, length)
                    continue
                else:
                    large = False
                    length = r - l + 1
                    maxlength = max(maxlength, length)
                    continue

            if large:
                if arr[r] > arr[r-1]:
                    l = r - 1
                elif arr[r] == arr[r-1]:
                    l = r
                    length = 1
                else:
                    large = False
                    length = r - l + 1 
            else:
                if arr[r] < arr[r-1]:
                    l = r - 1
                elif arr[r] == arr[r-1]:
                    l = r
                    length = 1
                else:
                    large = True
                    length = r - l + 1
            
            maxlength = max(maxlength, length)
        return maxlength



        