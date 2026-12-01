from collections import defaultdict, Counter
class Solution:

    def check(self, dict1: dict[str, int], dict2: dict[str, int]) -> bool:
        for key in dict1.keys():
            if dict2.get(key, 0) == 0:
                return False
            if dict2[key] != dict1[key]:
                return False

        for key in dict2.keys():
            if dict1.get(key, 0) == 0:
                return False
            if dict2[key] != dict1[key]:
                return False
            
        return True

    def checkInclusion(self, s1: str, s2: str) -> bool:
        window: int = len(s1)
        target: dict[str, int] = defaultdict(int)
        for ch in s1:
            target[ch] += 1
        
        for end in range(len(s2) - window + 1):
            cur: dict[str, int] = dict(Counter(s2[end:end+window]))
            if self.check(target, cur):
                print(target, cur)
                return True

        return False