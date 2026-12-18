class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """

        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        total_cost = prefix_cost[n]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):

                current = (
                    prefix_nums[i] *
                    (prefix_cost[i] - prefix_cost[j])
                )

                if j > 0:
                    current += k * (total_cost - prefix_cost[j])

                dp[i] = min(dp[i], dp[j] + current)

        return dp[n] + k * total_cost