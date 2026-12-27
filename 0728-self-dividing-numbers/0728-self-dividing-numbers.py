class Solution:
    def selfDividingNumbers(self, left: int, right: int):
        res = []
        for num in range(left, right + 1):
            if all(d != "0" and num % int(d) == 0 for d in str(num)):
                res.append(num)
        return res
