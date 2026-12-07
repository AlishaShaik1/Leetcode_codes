class Solution:
    def largestEven(self, s: str) -> str:
        def rec(n):
            if n==0:
                return ""

            r=n%10
            
            if r%2==0:
                return str(n)
            else:
                return rec(n//10)

        return rec(int(s))


            