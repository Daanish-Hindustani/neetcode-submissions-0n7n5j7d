class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0

        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(r,c, cnt):
            if not 0<=r<ROWS or not 0<=c<COLS or grid[r][c] != 1:
                return cnt
            
            grid[r][c] = 0

            return max(dfs(r+1, c, cnt+1), dfs(r-1, c, cnt+1), dfs(r, c+1, cnt+1), dfs(r, c-1, cnt+1))

        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    cnt = dfs(r,c,0)
                    print(cnt)
                    max_area = max(max_area, cnt)
        
        return max_area
            

            
            


