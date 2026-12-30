from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count=Counter(arr)

        for num in arr:
            if count[num]==1:
                k-=1

            if k==0:
                return num

        return ""