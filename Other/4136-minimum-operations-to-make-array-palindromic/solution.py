class Solution:
    def minOperations(self, nums: list[int]) -> int:
        a = {}

        def find(x):
            while a[x]!=x:
                a[x] = a[a[x]]
                x = a[x]
            return x

        res = 0
        n = len(nums)

        for i in range(n//2):
            b, c = nums[i], nums[n-1-i]
            if b == c:
                continue
            if b not in a:
                a[b] = b
            if c not in a:
                a[c] = c
                
            rb, rc = find(b), find(c)

            if rb != rc:
                a[rb] = rc
                res+=1
        return res
