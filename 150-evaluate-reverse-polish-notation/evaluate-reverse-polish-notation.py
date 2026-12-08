class Solution:
    def evalRPN(self,tokens:list[str])->int:
        s=[]
        for x in tokens:
            if x not in "+-*/":
                s.append(int(x))
            else:
                m=s.pop()
                n=s.pop()

                if x=="+":
                    s.append(n+m)
                elif x=="-":
                    s.append(n-m)
                elif x=="*":
                    s.append(n*m)
                elif x=="/":
                    s.append(int(n/m))
        return s[-1]