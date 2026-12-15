class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        dict={
            "0": "",
            "1": "",
            '2':'abc',
            '3':'def',
            '4':'ghi',
            '5':'jkl',
            '6':'mno',
            '7':'pqrs',
            '8':'tuv',
            '9':'wxyz',
        } 
        res=[]

        def helper(curr, index): 
            if len(curr)==len(digits): 
                res.append("".join(curr[:]))
                return  res
            
            currdigit = digits[index] # 2 
            mapping = dict[currdigit] #abc

            for ch in mapping: 
                curr.append(ch)
                helper(curr, index+1)
                curr.pop() 
        helper([],0)
        return res 





                