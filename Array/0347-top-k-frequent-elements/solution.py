from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        mc = count.most_common(k)
        ans = []
        for i in range(k):
            ans.append(mc[i][0])
        return ans
