class Solution:
    def stringHash(self, s: str, k: int) -> str:
        result = []
        base = ord('a')

        for start in range(0, len(s), k):
            total = 0
            for i in range(start, start + k):
                total += ord(s[i]) - base

            result.append(chr(base + total % 26))

        return ''.join(result)