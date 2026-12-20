class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        histogram = []
        max_area = 0
        for i, h in enumerate(heights):
            index = i
            while histogram and histogram[-1][1] > h:
                idx, ht = histogram.pop()
                max_area = max(max_area, ((i- idx) * ht))
                index = idx
            histogram.append((index,h))

        for i, h in histogram:
            max_area = max(max_area, (h * (len(heights)-i)))
        return max_area