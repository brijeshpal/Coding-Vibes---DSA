
class Solution:
    def matchReplacement(
        self,
        s: str,
        sub: str,
        mappings: list[list[str]]
    ) -> bool:

        n = len(s)
        m = len(sub)

        mapped = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            mapped[ord(old)][ord(new)] = True

        for i in range(n - m + 1):

            match = True

            for j in range(m):
                sub_char = sub[j]
                s_char = s[i + j]

                if sub_char == s_char:
                    continue

                if not mapped[ord(sub_char)][ord(s_char)]:
                    match = False
                    break

            if match:
                return True

        return False
