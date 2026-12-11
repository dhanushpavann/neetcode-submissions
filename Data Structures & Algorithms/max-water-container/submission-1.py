class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        m_a = 0

        while left<right:
            m_a = max(m_a,(right-left)*min(heights[left],heights[right]))
            if heights[left]<heights[right]:
                left += 1
            else:
                right -=1
        return m_a