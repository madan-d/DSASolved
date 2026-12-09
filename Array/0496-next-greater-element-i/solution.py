class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        output = []
        for i in nums1:
            for j in range(nums2.index(i),len(nums2)):
                if nums2[j]>i:
                    output.append(nums2[j])
                    break
                elif j==len(nums2)-1:
                    output.append(-1)        
        return output
