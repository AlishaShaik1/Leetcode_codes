class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        win_sum=sum(arr[:k])
        x=0

        if win_sum/k>=threshold:
            x += 1
            
        for i in range(k,len(arr)):
            win_sum+=arr[i]
            win_sum-=arr[i-k]
            
            if win_sum/k>=threshold:
                print(win_sum/k)
                x+=1
        return x