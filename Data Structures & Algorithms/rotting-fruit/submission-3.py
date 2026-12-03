class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m_rows, m_cols = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        q = deque() 

        # Add all rotten fruits to a queue
        for i in range(m_rows): 
            for j in range(m_cols): 
                if grid[i][j] == 2: 
                    q.append((i, j))

        minutes = 0 
        while q: 
            for _ in range(len(q)): 
                r, c = q.popleft() 
                
                for dr, dc in directions: 
                    nr, nc = r + dr, c + dc 
                    if 0 <= nr < m_rows and 0 <= nc < m_cols and grid[nr][nc] == 1: 
                        grid[nr][nc] = 2 
                        q.append((nr, nc))
            minutes += 1

        for i in range(m_rows): 
            for j in range(m_cols): 
                if grid[i][j] == 1: 
                    return -1 
        return minutes - 1 if minutes > 0 else 0 
        
