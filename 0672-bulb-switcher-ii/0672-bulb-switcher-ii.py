class Solution(object):
    def flipLights(self, n, presses):
        seen = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits > presses or (presses - bits) % 2 != 0:
                continue

            state = []

            for i in range(1, min(n, 6) + 1):
                bulb = 1

                if mask & 1:
                    bulb ^= 1
                if mask & 2 and i % 2 == 0:
                    bulb ^= 1
                if mask & 4 and i % 2 == 1:
                    bulb ^= 1
                if mask & 8 and i % 3 == 1:
                    bulb ^= 1

                state.append(bulb)

            seen.add(tuple(state))

        return len(seen)