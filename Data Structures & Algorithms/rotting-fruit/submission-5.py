class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time = 0
        fresh = 0

        ROWS, COLS = len(grid), len(grid[0])

        q = deque([])
        vals = [(1,0),(-1,0),(0,1),(0,-1)]

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1
        
        while fresh > 0 and q:
            for _ in range(len(q)):
                r,c = q.popleft()
                for nr,nc in vals:
                    NR, NC = r +nr, c+nc
                    if 0<=NR<ROWS and 0<=NC<COLS and grid[NR][NC] == 1:
                        fresh -= 1
                        grid[NR][NC] = 2
                        q.append((NR,NC))
            time += 1
           
        
        return time if fresh == 0 else -1
