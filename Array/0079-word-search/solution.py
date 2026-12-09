class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        choices=[(0,1),(1,0),(0,-1),(-1,0)]
        def backtrack(i,j,index,visited):
            if index==len(word):
                return True
           
            if i<0 or j<0 or i>=rows or j>=cols or visited[i][j] or board[i][j]!=word[index]:
                return False

            visited[i][j]=True
            for r,c in choices:         #choices
                row=r+i
                col=c+j
                if backtrack(row,col,index+1,visited):      #recursion
                    return True

            visited[i][j]=False
            return False

        rows=len(board)
        cols=len(board[0])
        visited=[]
        for i in range(rows):
            visited.append([False]*cols)
    
        for i in range(rows):
            for j in range(cols):
                if board[i][j]==word[0]:
                    if backtrack(i,j,0,visited):
                        return True
        return False
