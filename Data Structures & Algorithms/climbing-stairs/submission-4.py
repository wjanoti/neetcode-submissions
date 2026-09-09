class Solution:
    cache = {}
    def climbStairs(self, n: int) -> int:
        print(n)
        if n < 4:
            self.cache[n] = n
            return n
        if n in self.cache:
            return self.cache[n]
        self.cache[n] = self.climbStairs(n - 1) + self.climbStairs(n-2)

        return self.cache[n]