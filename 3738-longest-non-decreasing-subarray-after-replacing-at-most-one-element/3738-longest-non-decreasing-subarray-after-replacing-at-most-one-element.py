
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):

            L = left[i - 1] if i > 0 else 0
            R = right[i + 1] if i < n - 1 else 0

            if i == 0 or i == n - 1 or nums[i - 1] <= nums[i + 1]:
                ans = max(ans, L + 1 + R)

            else:
                ans = max(ans, L + 1, R + 1)

        return ans
