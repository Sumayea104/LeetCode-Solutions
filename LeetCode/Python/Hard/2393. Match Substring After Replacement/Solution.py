from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)

        for ch in set(sub):
            allowed[ch].add(ch)

        for old, new in mappings:
            allowed[old].add(new)
            
        n, m = len(s), len(sub)
        
        for i in range(n - m + 1):
            if all(s_ch in allowed[sub_ch] for sub_ch, s_ch in zip(sub, s[i : i + m])):
                return True
                
        return False