class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        result=[]
        total=sum(nums)
        left=0

        for num in nums:
            right=total-left-num

            result.append(abs(right-left))
            left+=num
        return result