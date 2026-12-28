class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        visible = [False] * n
        coverage = 0

        for i in range(n):
            coverage += diff[i]
            visible[i] = coverage > 0

        ans = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                ans += 1
                i += 3

        return ans