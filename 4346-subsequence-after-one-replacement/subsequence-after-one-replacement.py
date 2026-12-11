class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i, j,  n = 0, 0, len(s)
        for ch in t:
            if ch == s[i]:
                i += 1
                if i == n:
                    return True
                if j < i:
                    j = i
                    continue
            elif i == j:
                j += 1
                if j == n:
                    return True
                continue
            if ch == s[j]:
                j += 1
                if j == n:
                    return True
        return False