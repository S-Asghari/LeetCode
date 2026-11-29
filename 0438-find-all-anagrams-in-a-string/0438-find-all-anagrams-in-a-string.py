class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(s) < len(p):
            return []
        
        p_hash, s_hash = {}, {}
        for i in range(len(p)):
            c1, c2 = p[i], s[i]
            p_hash[c1] = p_hash.get(c1, 0) + 1
            s_hash[c2] = s_hash.get(c2, 0) + 1
        
        def checkMatch():
            for c in p_hash:
                if c not in s_hash or p_hash[c] != s_hash[c]:
                    return False
            return True

        res = []
        l, r = 0, len(p) - 1
        while r < len(s):
            if checkMatch():
                res.append(l)
            
            lc = s[l]
            s_hash[lc] -= 1
            if s_hash[lc] == 0:
                del s_hash[lc]
            l += 1

            r += 1
            if r < len(s):
                rc = s[r]
                s_hash[rc] = s_hash.get(rc, 0) + 1
        
        return res