class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        if strs =="": 
            return ""
        
        sorted_words = ["".join(sorted(w)) for w in strs] #nlogn 
        map=defaultdict(list) # space : O(n) 
        
        for word, s in zip(sorted_words, strs):
            map[word].append(s)
        
        return map.values()


            