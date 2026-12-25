class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r,c, val):
            if not 0<=r<ROWS or not 0<=c<COLS or board[r][c]!="O":
                return
            
            board[r][c] = val
            dfs(r+1, c, val)
            dfs(r-1, c, val)
            dfs(r, c+1, val)
            dfs(r, c-1, val)

        
        for r in range(ROWS):
            if board[r][0] == "O":
                dfs(r,c,"I")
            
            if board[r][COLS-1] == "O":
                dfs(r,c,"I")
        
        for c in range(COLS):
            if board[0][c] == "O":
                dfs(r,c,"I")
            
            if board[ROWS-1][c] == "O":
                dfs(r,c,"I")
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "I":
                    board[r][c] = "O"




