class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        row = len(triangle)
        frow = triangle[row-1]

        for r in range(row-2, -1, -1):
            for c in range(r+1):
                frow[c] = min(frow[c], frow[c+1]) + triangle[r][c]
        
        return frow[0]
