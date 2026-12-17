class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque([])
        INF = 2147483647
        directions = [(1,0),(-1,0),(0,1),(0,-1)]


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))
        


        while q:
            r,c = q.popleft()

            for nr, nc in directions:
                NR = r + nr
                NC = c + nc

                if 0<=NR<ROWS and 0<=NC<COLS and grid[NR][NC] != -1 and grid[NR][NC] == INF:
                    grid[NR][NC] = grid[r][c] + 1
                    q.append((NR, NC))
        



