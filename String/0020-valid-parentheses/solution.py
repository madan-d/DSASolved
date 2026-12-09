class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        for i in s:
            if i in ('(','{','['):
                stk.append(i)
            elif i in (')','}',']') and len(stk)!=0:
                if i==')' and stk[-1]=='(':
                    stk.pop()
                elif i=='}' and stk[-1]=='{':
                    stk.pop()
                elif i==']' and stk[-1]=='[':
                    stk.pop()
                else:
                    return False
            else:
                return False
        return not stk
