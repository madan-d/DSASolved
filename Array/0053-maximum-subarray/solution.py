class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        globalmaxsum = nums[0]
        maxsum = nums[0]

        for i in range(1,len(nums)):
            maxsum = max(nums[i], maxsum+nums[i])
            globalmaxsum = max(maxsum,globalmaxsum)
        return globalmaxsum
