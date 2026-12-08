class Solution:
    def calPoints(self, operations: List[str]) -> int:
        s=[]
        for ch in operations:
            if ch not in "CD+":
                s.append(int(ch))

            elif ch=="+":
                s.append(s[-1]+s[-2])
            elif ch=="D":
                s.append(2*s[-1])
            elif ch=="C":
                s.pop()
        return sum(s)



