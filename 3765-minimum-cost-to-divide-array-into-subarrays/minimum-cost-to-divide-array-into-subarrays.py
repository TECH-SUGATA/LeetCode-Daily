class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        # Create prefix sums
        pre_nums = [0] * (n + 1)
        pre_cost = [0] * (n + 1)

        for i in range(n):
            pre_nums[i + 1] = pre_nums[i] + nums[i]
            pre_cost[i + 1] = pre_cost[i] + cost[i]

        # DP array
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # Calculate minimum cost
        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                nums_sum = pre_nums[j + 1]
                cost_sum = pre_cost[j + 1] - pre_cost[i]

                extra = k * (pre_cost[n] - pre_cost[i])

                total = nums_sum * cost_sum + extra + dp[j + 1]

                dp[i] = min(dp[i], total)

        return dp[0]