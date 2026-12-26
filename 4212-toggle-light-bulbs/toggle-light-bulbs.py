from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = [False] * 101

        for bulb in bulbs:
            on[bulb] = not on[bulb]

        return [i for i in range(1, 101) if on[i]]