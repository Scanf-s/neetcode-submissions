from collections import defaultdict, Counter
class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:
        window: int = len(s1)
        target: dict[str, int] = defaultdict(int)
        for ch in s1:
            target[ch] += 1
        
        for end in range(len(s2) - window + 1):
            cur: dict[str, int] = dict(Counter(s2[end:end+window]))
            if target == cur:
                return True

        return False