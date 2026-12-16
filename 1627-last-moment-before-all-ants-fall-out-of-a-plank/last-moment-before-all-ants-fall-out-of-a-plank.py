class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        left_time = max(left, default=0)
        right_time = n - min(right, default=n)

        return max(left_time, right_time)