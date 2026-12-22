class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window=len(s1)
        x=Counter(s1)
        for i in range(len(s2)-window+1):
            y=Counter(s2[i:i+window])

            if y==x:
                return True
        return False