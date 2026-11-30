from collections import deque

class Solution:
    def collectTheCoins(self, coins: list[int], edges: list[list[int]]) -> int:
        n = len(coins)
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        remaining = n

        # Phase 1: remove coinless leaves
        q = deque(i for i in range(n) if len(adj[i]) <= 1 and coins[i] == 0)
        while q:
            u = q.popleft()
            remaining -= 1
            for v in adj[u]:
                adj[v].discard(u)
                if len(adj[v]) == 1 and coins[v] == 0:
                    q.append(v)
            adj[u].clear()

        # Phase 2: remove two layers of leaves (they all have coins now)
        for _ in range(2):
            leaves = [i for i in range(n) if len(adj[i]) == 1]
            for u in leaves:
                remaining -= 1
                for v in adj[u]:
                    adj[v].discard(u)
                adj[u].clear()

        return max(0, 2 * (remaining - 1))