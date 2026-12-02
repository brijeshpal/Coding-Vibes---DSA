
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a

            parent[root_b] = root_a
            size[root_a] += size[root_b]

        for a, b in pairs:
            union(a, b)

        components = {}

        for i in range(n):
            root = find(i)

            if root not in components:
                components[root] = []

            components[root].append(i)

        result = list(s)

        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            indices.sort()

            for index, char in zip(indices, chars):
                result[index] = char

        return "".join(result)
