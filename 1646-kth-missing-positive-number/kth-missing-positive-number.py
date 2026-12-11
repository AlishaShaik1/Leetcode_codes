class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        result=[]
        for i in range(1,max(arr)+k+1):
            if i not in arr:
                result.append(i)
        print(result)
        return result[k-1]