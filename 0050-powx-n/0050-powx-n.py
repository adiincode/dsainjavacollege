from decimal import Decimal, getcontext

ctx = getcontext()
ctx.prec = 60
ctx.Emax = 999999999
ctx.Emin = -999999999


class Solution:
    def myPow(self, x: float, n: int) -> float:
        base = Decimal(str(x))
        exp = abs(n)
        ans = Decimal(1)
        while exp:
            if exp & 1:
                ans *= base
            exp >>= 1
            if exp:
                base *= base
        if n < 0:
            ans = Decimal(1) / ans
        return float(ans)
