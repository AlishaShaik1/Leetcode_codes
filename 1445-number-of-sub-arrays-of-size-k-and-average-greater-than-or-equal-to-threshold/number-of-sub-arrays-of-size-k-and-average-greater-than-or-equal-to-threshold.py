class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        left=0
        win_sum=0
        count=0
        target=k*threshold

        for right in range(len(arr)):
            win_sum+=arr[right]

            if right - left + 1 == k:
                if win_sum >= target:
                    count += 1

                win_sum -= arr[left]
                left += 1

        return count