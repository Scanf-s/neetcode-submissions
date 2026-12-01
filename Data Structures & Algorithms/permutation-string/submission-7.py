from collections import defaultdict
class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        window: int = len(s1)
        target: dict[str, int] = defaultdict(int)
        for ch in s1:
            target[ch] += 1
        
        cur: dict[str, int] = defaultdict(int)
        for i in range(window):
            cur[s2[i]] += 1
        
        start: int = 0
        for end in range(window, len(s2)):
            if target == cur:
                return True
            
            cur[s2[end]] += 1
            cur[s2[start]] -= 1
            if cur[s2[start]] == 0:
                del cur[s2[start]]
            start += 1

        if target == cur:
            return True
        return False