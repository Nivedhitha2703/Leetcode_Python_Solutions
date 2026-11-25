class Solution:
    def countPrimes(self, n: int) -> int:

        if n <= 2:
            return 0

        is_prime = bytearray([1]) * n

        is_prime[0] = 0
        is_prime[1] = 0

        p = 2

        while p * p < n:

            if is_prime[p]:
                for i in range(p * p, n, p):
                    is_prime[i] = 0

            p += 1

        return sum(is_prime)
