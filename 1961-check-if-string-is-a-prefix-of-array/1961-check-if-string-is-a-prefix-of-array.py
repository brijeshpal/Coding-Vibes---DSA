
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        index = 0

        for word in words:
            if s[index:index + len(word)] != word:
                return False

            index += len(word)

            if index == len(s):
                return True

            if index > len(s):
                return False

        return False
