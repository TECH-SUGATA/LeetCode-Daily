
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # Longest arithmetic subarray ending at each index
        pre = [[1, 0] for _ in range(n)]
        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if i > 1 and pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]

            ans = max(ans, pre[i][0])

        if ans == n:
            return n

        # We can always extend an existing sequence by one
        ans += 1

        # Longest arithmetic subarray starting at each index
        suf = [[1, 0] for _ in range(n)]

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if i < n - 2 and suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]

        # Try changing each middle element
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]

            if diff % 2 != 0:
                continue

            d = diff // 2

            if pre[i - 1][1] == d:
                ans = max(ans, pre[i - 1][0] + 2)

            if suf[i + 1][1] == d:
                ans = max(ans, suf[i + 1][0] + 2)

            if (pre[i - 1][1] == d and
                suf[i + 1][1] == d):
                ans = max(
                    ans,
                    pre[i - 1][0] + suf[i + 1][0] + 1
                )

        return ans
