class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = list(Counter(arr).values())
        return len(freq) == len(set(freq))