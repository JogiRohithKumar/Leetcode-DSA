import collections


class Solution:
    __slots__ = ()

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        if not pairs or len(s) <= 1:
            return s

        n: int = len(s)
        parent: list[int] = list(range(n))
        rank: list[int] = [0] * n
        for u, v in pairs:
            while u != parent[u]:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while v != parent[v]:
                parent[v] = parent[parent[v]]
                v = parent[v]

            if u != v:
                ru = rank[u]
                rv = rank[v]
                if ru < rv:
                    parent[u] = v
                elif ru > rv:
                    parent[v] = u
                else:
                    parent[v] = u
                    rank[u] = ru + 1
        groups: collections.defaultdict[int, list[int]] = (
            collections.defaultdict(list)
        )
        for i in range(n):
            if parent[i] == i and rank[i] == 0:
                continue

            root = i
            while root != parent[root]:
                parent[root] = parent[parent[root]]
                root = parent[root]

            groups[root].append(i)
        if not groups:
            return s

        res: list[str] = list(s)
        for idx_list in groups.values():
            chars = [s[idx] for idx in idx_list]
            chars.sort()
            for idx, ch in zip(idx_list, chars):
                res[idx] = ch

        return "".join(res)