# -------------------
# TIME LIMIT EXCEEDED
# -------------------
# from collections import defaultdict

# class Solution:
    # def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # m, n = len(board), len(board[0])
        # locations = defaultdict(set)
        # for i in range(m):
        #     for j in range(n):
        #         locations[board[i][j]].add((i, j))

        # directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        # def dfs(word, i, j, seen):
        #     if not word:
        #         return True
            
        #     c = word[0]
        #     if c not in locations:
        #         return False

        #     for di, dj in directions:
        #         ni, nj = i + di, j + dj
        #         if 0 <= ni < m and 0 <= nj < n and (ni, nj) in locations[c] and (ni, nj) not in seen:
        #             seen.add((ni, nj))
        #             if dfs(word[1:], ni, nj, seen):
        #                 return True
        #             seen.remove((ni, nj))
        #     return False

        # res = []

        # for word in words:
        #     c = word[0]
        #     if c not in locations:
        #         continue
        #     for i, j in locations[c]:
        #         if dfs(word[1:], i, j, {(i, j)}):
        #             res.append(word)
        #             break
        
        # return res
        
        # Let's assume W = number of words, and L = length of the longest word
        # Time Complexity: O(W · m . n · L · 3^L)
        # Space Complexity: O(m . n + L^2)

# ----------
# Using Trie
# ----------
class TrieNode():
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True 

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)
    
        m, n = len(board), len(board[0])
        res, seen = set(), set()

        def dfs(i, j, node, word):
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] not in node.children or (i, j) in seen:
                return
            
            seen.add((i, j))
            node = node.children[board[i][j]]
            word += board[i][j]
            if node.isWord:
                res.add(word)
            dfs(i + 1, j, node, word)
            dfs(i, j + 1, node, word)
            dfs(i - 1, j, node, word)
            dfs(i, j - 1, node, word)
            seen.remove((i, j))
        
        for i in range(m):
            for j in range(n):
                dfs(i, j, root, "")
        
        return list(res)