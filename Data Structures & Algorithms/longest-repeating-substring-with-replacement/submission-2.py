from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start: int = 0
        lrc: int = 0
        word_counter: dict[str, int] = defaultdict(int)
        for end in range(len(s)):
            word_counter[s[end]] += 1
            if (end - start + 1) - max(word_counter.values()) <= k:
                lrc = max(lrc, end - start + 1)
            
            while (end - start + 1) - max(word_counter.values()) > k:
                word_counter[s[start]] -= 1
                start += 1
                
        return lrc
