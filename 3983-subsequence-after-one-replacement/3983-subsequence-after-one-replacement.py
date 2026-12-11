
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        prefix = [m + 1] * (n + 1)
        prefix[0] = 0

        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            prefix[i + 1] = j + 1
            j += 1

        suffix = [-1] * (n + 1)
        suffix[n] = m

        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        for i in range(n):
            if prefix[i] < suffix[i + 1]:
                return True

        return False
