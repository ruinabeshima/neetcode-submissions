class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if len(grid) == 0 or len(grid[0]) == 0:
            return 0 

        rows, cols = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        max_area = 0 

        def bfs(i, j): 
            q = deque() 
            q.append((i, j))
            area = 0 

            while q: 
                r, c = q.popleft() 
                area += 1 
                for dr, dc in directions: 
                    nr, nc = r + dr, c + dc 
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1: 
                        grid[nr][nc] = 0 
                        q.append((nr, nc))

            return area 

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1: 
                    grid[i][j] = 0
                    max_area = max(max_area, bfs(i , j)) 
        
        return max_area 
