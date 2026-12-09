class Solution:
    def check(self, nums: List[int]) -> bool:
        sortnums = sorted(nums)
        
        if sortnums == nums:
            return True

        for i in range(len(sortnums)):
            ele = nums.pop(0)
            nums.append(ele)
            if sortnums == nums:
                return True
                
        return False
