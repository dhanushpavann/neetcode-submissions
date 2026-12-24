class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_f = 0
        res = 0
        count = {}

        for right,c in enumerate(s):
            count[c] = 1 + count.get(c,0)
            max_f = max(max_f,count[c])

            while (right-left+1) - max_f >k:
                count[s[left]] -=1
                left+=1
            res = max(res,(right-left+1))

        return res