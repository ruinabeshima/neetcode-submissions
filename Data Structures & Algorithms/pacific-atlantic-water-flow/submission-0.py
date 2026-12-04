class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if len(heights) == 0 or len(heights[0]) == 0: 
            return []

        m_rows, m_cols = len(heights), len(heights[0])
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        pacific, atlantic = set(), set() 

        q = deque() 


        def bfs(q, ocean): 
            visited = set()
            for r, c in q: 
                visited.add((r, c)) 

            while q: 
                r, c = q.popleft()
                ocean.add((r, c))

                for dr, dc in directions: 
                    nr, nc = r + dr, c + dc 
                    if 0 <= nr < m_rows and 0 <= nc < m_cols and heights[nr][nc] >= heights[r][c] and (nr, nc) not in visited: 
                        visited.add((nr, nc))
                        q.append((nr, nc))



        # Pacific 
        for i in range(m_cols): 
            q.append((0, i))
        for j in range(m_rows): 
            q.append((j, 0))
        bfs(q, pacific)


        # Atlantic 
        for i in range(m_rows): 
            q.append((i, m_cols - 1))
        for j in range(m_cols): 
            q.append((m_rows - 1, j))
        bfs(q, atlantic)

        # Compare 
        res = []
        for coords in atlantic: 
            if coords in pacific: 
                res.append(list(coords))
        return res 

        