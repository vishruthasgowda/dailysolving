from collections import Counter


class Solution(object):
    def minDeletion(self, s, k):
        freq = sorted(Counter(s).values(), reverse=True)
        return sum(freq[k:])
