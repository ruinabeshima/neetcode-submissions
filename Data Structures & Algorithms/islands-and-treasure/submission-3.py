class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m_rows, m_cols = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        q = deque() 
        visited = set() 
        for i in range(m_rows): 
            for j in range(m_cols): 
                if grid[i][j] == 0: 
                    q.append((i, j)) # Put all treature cells into a queue 
                    visited.add((i, j))

        dist = 0 
        while q: 
            for _ in range(len(q)):
                r, c = q.popleft() 
                grid[r][c] = dist 

                for dr, dc in directions: 
                    nr, nc = r + dr, c + dc 
                    if 0 <= nr < m_rows and 0 <= nc < m_cols and (nr, nc) not in visited and grid[nr][nc] > 10000: 
                        visited.add((nr, nc))
                        q.append((nr, nc))

            dist += 1 



