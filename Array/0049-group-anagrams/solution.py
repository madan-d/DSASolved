from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = defaultdict(list)
        for s in strs:
            keys = tuple(sorted(s))
            out[keys].append(s) 
        return list(out.values())
