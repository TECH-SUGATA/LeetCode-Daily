
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()

        for mask in range(16):
            count = bin(mask).count("1")

            if count <= presses and (presses - count) % 2 == 0:
                state = []

                for i in range(min(n, 6)):
                    bulb = 1

                    # Button 1: Flip all bulbs
                    if mask & 1:
                        bulb ^= 1

                    # Button 2: Flip even-numbered bulbs
                    if mask & 2 and (i + 1) % 2 == 0:
                        bulb ^= 1

                    # Button 3: Flip odd-numbered bulbs
                    if mask & 4 and (i + 1) % 2 == 1:
                        bulb ^= 1

                    # Button 4: Flip bulbs 1, 4, 7, ...
                    if mask & 8 and (i + 1) % 3 == 1:
                        bulb ^= 1

                    state.append(bulb)

                seen.add(tuple(state))

        return len(seen)
