class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 6)
        ans = set()

        for mask in range(16):
            k = mask.bit_count()

            if k > presses or (presses - k) % 2 != 0:
                continue

            bulbs = []

            for i in range(m):
                state = 1

                if mask & 1:
                    state ^= 1

                if mask & 2 and (i + 1) % 2 == 0:
                    state ^= 1

                if mask & 4 and (i + 1) % 2 == 1:
                    state ^= 1

                if mask & 8 and i % 3 == 0:
                    state ^= 1

                bulbs.append(state)

            ans.add(tuple(bulbs))

        return len(ans)