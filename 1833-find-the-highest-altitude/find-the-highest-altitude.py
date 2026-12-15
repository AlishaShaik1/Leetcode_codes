class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        current=0
        result=0
        for i in range(len(gain)):
            current+=gain[i]
            result=max(current,result)
        return result