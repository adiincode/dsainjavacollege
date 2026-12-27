import bisect

class Solution:
    def nextGreatestLetter(self, letters, target: str) -> str:
        i = bisect.bisect_right(letters, target)
        return letters[i] if i < len(letters) else letters[0]
