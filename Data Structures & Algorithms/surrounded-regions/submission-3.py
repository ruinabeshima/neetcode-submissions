class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m_rows, m_cols = len(board), len(board[0])
        visited = set()
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        """
        X O X X 
        O X O X 
        X O X O 
        O X O X 
        """

    
        def findPath(r, c): 
            visited = {(r, c)}
            q = deque() 
            q.append((r, c))
            surrounded = True

            while q: 
                cr, cc = q.popleft() 

                if cr == 0 or cr == m_rows - 1 or cc == 0 or cc == m_cols - 1: 
                    surrounded = False
                    break

                for dr, dc in directions: 
                    nr, nc = cr + dr, cc + dc 
                    if 0 <= nr < m_rows and 0 <= nc < m_cols and (nr, nc) not in visited and board[nr][nc] == "O": 
                        q.append((nr, nc))
                        visited.add((nr, nc))

            if surrounded: 
                for r, c in visited: 
                    board[r][c] = "X"


        for i in range(m_rows): 
            for j in range(m_cols): 
                if board[i][j] == "O": 
                    findPath(i, j)
