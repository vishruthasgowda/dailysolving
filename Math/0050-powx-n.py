class Solution:
    def myPow(self, x: float, n: int) -> float:
        e = -n if n < 0 else n
        result = 1.0
        base = x
        while e:
            if e & 1:
                result *= base
            base *= base
            e >>= 1
        return 1 / result if n < 0 else result
