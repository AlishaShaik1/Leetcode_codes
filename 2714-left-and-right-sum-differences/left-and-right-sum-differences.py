class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        result=[]
        pre=[0]*len(nums)
        suf=[0]*len(nums)
        pre[0]=0
        suf[-1]=0
        for i in range(1,len(nums)):
            pre[i]=pre[i-1]+nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            suf[i]=suf[i+1]+nums[i+1]
        for i in range(len(nums)):
            result.append(abs(pre[i]-suf[i]))
        print(pre)
        print(suf)
        return result