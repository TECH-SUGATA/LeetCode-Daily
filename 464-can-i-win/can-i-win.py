
class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:

        if desiredTotal <= 0:
            return True

        total = maxChoosableInteger * (maxChoosableInteger + 1) // 2

        if total < desiredTotal:
            return False

        if maxChoosableInteger >= desiredTotal:
            return True

        dp = {}

        def dfs(mask, remaining):

            if mask in dp:
                return dp[mask]

            for i in range(1, maxChoosableInteger + 1):

                bit = 1 << (i - 1)

                # Skip already chosen numbers
                if mask & bit:
                    continue

                # Win immediately, or force opponent to lose
                if i >= remaining or not dfs(mask | bit, remaining - i):
                    dp[mask] = True
                    return True

            dp[mask] = False
            return False

        return dfs(0, desiredTotal)
