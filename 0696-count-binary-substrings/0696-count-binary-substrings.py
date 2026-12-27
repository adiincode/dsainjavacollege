class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        groups = []
        run = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                run += 1
            else:
                groups.append(run)
                run = 1
        groups.append(run)
        return sum(min(groups[i], groups[i + 1]) for i in range(len(groups) - 1))
