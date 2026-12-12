class Solution:
    def countBits(self, n: int) -> List[int]:
        count_list = []

        for i in range(n+1):
            count = 0
            while i > 0:
                if i & 1 == 1:
                    count += 1
                i = i >> 1
            count_list.append(count)
        return count_list