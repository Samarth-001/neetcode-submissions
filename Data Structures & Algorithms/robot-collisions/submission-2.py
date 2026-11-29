class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:

        robots = [
            (positions[i], healths[i], directions[i], i)
            for i in range(len(positions))
        ]

        robots.sort()

        st = []

        for pos, health, direction, i in robots:

            if direction == 'R':
                st.append(i)

            else:
                while st and health > 0:

                    if healths[st[-1]] > health:
                        healths[st[-1]] -= 1
                        health = 0

                    elif healths[st[-1]] == health:
                        st.pop()
                        health = 0

                    else:
                        st.pop()
                        health -= 1

                healths[i] = health

        survivors = []

        for i in st:
            survivors.append(i)

        for pos, health, direction, i in robots:
            if direction == 'L' and healths[i] > 0:
                survivors.append(i)

        survivors.sort()

        return [healths[i] for i in survivors]