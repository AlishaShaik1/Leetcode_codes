class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        win_sum=sum(nums[:k])
        max_sum=win_sum

        for i in range(k,len(nums)):
            win_sum+=nums[i]
            win_sum-=nums[i-k]
            max_sum=max(win_sum,max_sum)
        return max_sum/k