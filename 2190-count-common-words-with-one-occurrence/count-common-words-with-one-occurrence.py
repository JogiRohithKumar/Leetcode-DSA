class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        x1 = {}
        x2 = {}
        n1 = len(words1)
        n2 = len(words2)
        ans = 0
        for i in range(n1):
            x1[words1[i]] = x1.get(words1[i], 0) + 1
        for i in range(n2):
            x2[words2[i]] = x2.get(words2[i], 0) + 1
        for i in range(n1):
            if x1.get(words1[i], 0) == 1 and x2.get(words1[i], 0) == 1:
                ans += 1
        return ans