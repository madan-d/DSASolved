class Solution:
    def reverse(self, x: int) -> int:
        inp = abs(x)
        res = 0
        MAX_INT = 2147483647
        while inp>0:
            res = (res*10)+(inp%10)
            inp//=10
        if not (-2**31 <= res <= 2**31 - 1):
            return 0
        if x<0:
            return res-(res)*2
        else:
            return res
