class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:

        st = []
        out = [0] * len(heights)

        for i in range(len(heights) - 1, -1, -1):
            height = heights[i]

            count = 0

            while st and st[-1] < height:
                st.pop()
                count += 1

            if st:
                count += 1

            out[i] = count
            st.append(height)

        return out