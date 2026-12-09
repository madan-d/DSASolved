class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        target = 1
        
        for n in nums:
            if n<1:
                next
            elif n == target:
                target += 1
            else:
                return target
        return target
