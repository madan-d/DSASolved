class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        hashset = {}

        for i in range(len(nums)):
            if nums[i] in hashset:
                hashset[nums[i]] += 1
            else:
                hashset[nums[i]] = 1

        for i in hashset.keys():
            if hashset[i] == 1:
                return i
