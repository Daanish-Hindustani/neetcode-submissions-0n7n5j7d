class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])

        pac, alt = set(), set()

        def dfs(r,c,visited, prev):
            if not 0<=r<ROWS or not 0<=c<COLS or (r,c) in visited or heights[r][c] <= prev:
                return
            

            visited.add((r,c))
            prev = heights[r][c]

            dfs(r+1, c, visited, prev)
            dfs(r-1, c, visited, prev)
            dfs(r, c+1, visited, prev)
            dfs(r, c-1, visited, prev)
        

        for c in range(COLS):
            dfs(0, c, pac, -1)
            dfs(ROWS-1, c, alt, -1)

        for r in range(ROWS):
            dfs(r, 0, pac, -1)
            dfs(0, COLS-1, alt, -1)
        
        
        res = []

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in alt:
                    res.append((r,c))
        
        return res

        



