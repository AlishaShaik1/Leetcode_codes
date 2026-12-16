class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        result=[]
        seen=set()
        n=len(nums)
        pre=[0]*n
        suf=[0]*n

        for i in range(n):
            seen.add(nums[i])
            pre[i]=len(seen)
        seen.clear()
        for i in range(n-1,-1,-1):
            suf[i]=len(seen)
            seen.add(nums[i])

        for i in range(n):
            result.append(pre[i]-suf[i])

        return result