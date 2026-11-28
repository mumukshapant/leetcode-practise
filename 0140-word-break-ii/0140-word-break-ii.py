class TrieNode:
    def __init__(self):
        self.isEnd = False
        self.children = [None] * 26  # For lowercase English letters

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            index = ord(char) - ord("a")
            if not node.children[index]:
                node.children[index] = TrieNode()
            node = node.children[index]
        node.isEnd = True

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        trie = Trie()
        for word in wordDict:
            trie.insert(word)
        
        dp={} 

        for start in range(len(s),-1,-1):
            validsentence= [] 
            currnode= trie.root 

            for end in range(start , len(s)): 
                ch= s[end] # st = 8, end=10 (dog)
                index= ord(ch)-ord('a') #6 

                if not currnode.children[index]: 
                    break
                
                currnode = currnode.children[index] # currnode = 'g' 

                #check if we found a valid word 
                if currnode.isEnd: #true 
                    current_word=s[start:end+1] #dog
                    if end == len(s) - 1:
                        validsentence.append(current_word)
                    else:
                        # If it's not the last word, append it to each sentence formed by the remaining substring
                        sentences_from_next_index = dp.get(end + 1, [])
                        for sentence in sentences_from_next_index:
                            validsentence.append(
                                current_word + " " + sentence
                            )

            # Store the valid sentences in dp
            dp[start] = validsentence

        # Return the sentences formed from the entire string
        return dp.get(0, [])


        