
class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = list(s)

        for i in range(1, len(arr), 2):
            shift = int(arr[i])

            arr[i] = chr(ord(arr[i - 1]) + shift)

        return "".join(arr)