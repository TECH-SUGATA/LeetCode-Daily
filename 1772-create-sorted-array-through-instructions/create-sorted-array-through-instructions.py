class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        MOD = 10**9 + 7

        nums = sorted(set(instructions))
        rank = {num: i + 1 for i, num in enumerate(nums)}

        n = len(nums)
        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        ans = 0

        for i, num in enumerate(instructions):
            idx = rank[num]

            smaller = query(idx - 1)
            greater = i - query(idx)

            ans = (ans + min(smaller, greater)) % MOD

            update(idx)

        return ans