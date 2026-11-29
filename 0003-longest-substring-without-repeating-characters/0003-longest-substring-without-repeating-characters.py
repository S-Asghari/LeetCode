class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substring = set()
        longest = 0
        l, r = 0, 0
        while r < len(s):
            if s[r] not in substring:
                substring.add(s[r])
                longest = max(longest, len(substring))
            else:
                while s[l] != s[r]:
                    substring.remove(s[l])
                    l += 1
                l += 1
            r += 1
        return longest