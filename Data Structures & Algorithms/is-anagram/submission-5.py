class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        char_map = {}
        for c in s:
            if c in char_map:
                char_map[c] += 1
            else:
                char_map[c] = 1
        for c in t:
            if c in char_map:
                char_map[c] -= 1
        for c in char_map:
            if char_map[c] != 0:
                return False
        return True
                
            
        