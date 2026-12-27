class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        # two hashmaps
        needed, window = {}, {}

        # hashmap of counts in string t
        for ch in t:
            needed[ch] = 1+ needed.get(ch, 0)

        # two count vars
        need, have = len(needed), 0
        # two result vars
        res, resLen = [-1, -1], float('inf')
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            # if c in needed map and counts in both maps for c is same then increament have count
            if c in needed and needed[c] == window[c]:
                have += 1

            # while need count is equal to have count update res and res length and then keep shrinking window till condition is no longer true
            while need == have:
                if (r-l+1) < resLen:
                    res = [l,r]
                    resLen = (r-l+1)
                window[s[l]] -= 1 # decrease count of leftmost char in the window
                if s[l] in needed and window[s[l]] < needed[s[l]]:
                    have -= 1
                l+=1
        # return result
        l, r = res
        return s[l:r+1] if resLen != float('inf') else "" 


            
