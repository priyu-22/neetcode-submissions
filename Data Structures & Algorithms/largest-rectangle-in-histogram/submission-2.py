class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        histogram = []
        max_area = 0
        for i, h in enumerate(heights):
            index = i
            if histogram:
                while histogram and histogram[-1][1] > h:
                    cur_area = (i- histogram[-1][0]) * histogram[-1][1]
                    max_area = max(max_area, cur_area)
                    index = histogram[-1][0]
                    histogram.pop()
            histogram.append((index,h))

        if histogram:
            n = len(heights)
            while histogram:
                i, h = histogram.pop()
                max_area = max(max_area, (h * (n-i)))
        return max_area