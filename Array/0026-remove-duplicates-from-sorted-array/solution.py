class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        if n<1:
            return 1
        
        unique = 0
        k=1
        parse = 1

        for i in range(n-1):
            if nums[unique] != nums[parse]:
                k+=1
                nums[unique+1], nums[parse] = nums[parse], nums[unique+1]
                unique+=1
                parse+=1
            else:
                parse+=1

        return k
