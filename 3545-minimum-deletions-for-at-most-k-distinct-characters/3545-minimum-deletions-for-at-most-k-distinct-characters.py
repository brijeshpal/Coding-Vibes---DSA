
from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        frequencies = sorted(freq.values(), reverse=True)

        return sum(frequencies[k:])
