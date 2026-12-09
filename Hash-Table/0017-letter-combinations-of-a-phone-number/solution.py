class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }

        if digits=="":
            return []
        
        def backtrack(ind, com):
            if ind == len(digits):
                res.append(com[:])
                return
            
            for letter in mapping[digits[ind]]:
                backtrack(ind + 1, com + letter)

        res = []
        backtrack(0, "")

        return res
