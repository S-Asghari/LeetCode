from collections import deque

class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        # -------------------
        # TIME LIMIT EXCEEDED
        # -------------------
        # m, n = len(grid), len(grid[0])
        # directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        # visited = set((0, 0))

        # def dfs(i, j, k):            
        #     if i == m-1 and j == n-1:
        #         if grid[i][j] == 0 or k > 0:
        #             return 0
        #         else:
        #             return -1

        #     min_steps = float('inf')
        #     for di, dj in directions:
        #         ni, nj = i + di, j + dj
        #         if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in visited:
        #             nk = k - grid[ni][nj]
        #             if nk < 0:
        #                 continue
        #             visited.add((ni, nj))
        #             d = dfs(ni, nj, nk)
        #             visited.remove((ni, nj))
        #             if d != -1:
        #                 min_steps = min(min_steps, d + 1)
            
        #     if min_steps == float('inf'):
        #         min_steps = -1
        #     return min_steps

        
        # return dfs(0, 0, k)

        # ------------
        # BFS Solution
        # ------------
        m, n = len(grid), len(grid[0])
        
        if k >= (m-1) + (n-1):
            return m + n - 2

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        q = deque([(0, (0, 0, k))]) # (steps taken, (i, j, removal left))
        visited = set((0, 0, k))

        while q:
            steps, (i, j, removal_left) = q.popleft()
            
            if (i, j) == (m-1, n-1):
                return steps
            
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if \
                0 <= ni < m and \
                0 <= nj < n and \
                removal_left >= grid[ni][nj] and \
                (ni, nj, removal_left - grid[ni][nj]) not in visited:
                    visited.add((ni, nj, removal_left - grid[ni][nj]))
                    q.append((steps + 1, (ni, nj, removal_left - grid[ni][nj])))
                    
        return -1 