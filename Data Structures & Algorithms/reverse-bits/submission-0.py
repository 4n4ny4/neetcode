class Solution:
    def reverseBits(self, n: int) -> int:
        count = 0
        integer = 0
        # mistake: can't say while n > 0 bc it will fail if n has leading zeroes
        for _ in range(32):
            integer = (integer << 1) | (n&1)
            n >>= 1
        return integer