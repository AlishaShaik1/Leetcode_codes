class Solution:
    def isValid(self, s: str) -> bool:
        x=[]

        for ch in s:
            if ch=='(' or ch=='{' or ch=='[':
                x.append(ch)
            else:
                if len(x)==0:
                    return False

                v=x.pop()

                if ((ch==')' and v!= '(') or (ch == '}' and v!= '{') or (ch==']' and v!='[')):
                    return False
                    
        return len(x) == 0