class Solution:
    def valueAfterKSeconds(self, n: int, k: int) -> int:
        nums=[1]*n
        mod=10**9+7

        for _ in range(k):
            for j in range(1, n):
                nums[j]=(nums[j]+nums[j-1])%mod

        return nums[-1]