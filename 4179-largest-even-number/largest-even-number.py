class Solution:
    def largestEven(self, s: str) -> str:
        def rec(n):
            if n=="":
                return ""

            r=int(n[-1])
            
            if r%2==0:
                return n
            else:
                return rec(n[:-1])

        return rec(s)


            