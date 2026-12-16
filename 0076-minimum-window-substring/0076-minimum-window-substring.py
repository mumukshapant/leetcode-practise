class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """

        smap = {} #have
        tmap = {} #need 

        i,j = 0,0
        count = 0
        minlen = float("infinity")
        sindex = -1 

        for char in t: 
            smap[char] = smap.get(char, 0) + 1

        while j < len(s): 
            if s[j] in smap: #means current character s , occurs in t
                smap[s[j]] -= 1
                if smap[s[j]] >= 0:
                    count += 1

            while count == len(t): 
                if j - i + 1 < minlen: 
                    minlen = j - i + 1
                    sindex = i

                if s[i] in smap:
                    smap[s[i]] += 1
                    if smap[s[i]] > 0: 
                        count -= 1
                i += 1

            j += 1

        return "" if minlen == float("infinity") else s[sindex : sindex + minlen]
