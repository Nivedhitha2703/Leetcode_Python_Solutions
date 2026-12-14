class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            ans = 0
            dp = [[0] * n for _ in range(m)]

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if grid[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            ) + 1

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])