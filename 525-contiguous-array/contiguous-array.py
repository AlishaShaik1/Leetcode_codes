class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        max_len = 0 
        seen = {0: -1}
        prefix_sum = 0 

        for i, val in enumerate(nums):
            prefix_sum += 1 if val == 1 else -1
            if prefix_sum in seen:
                max_len = max(max_len, i - seen[prefix_sum])
            else:
                seen[prefix_sum] = i 

        return max_len