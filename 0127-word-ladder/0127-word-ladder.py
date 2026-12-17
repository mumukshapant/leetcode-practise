class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        ind_ch_dict = defaultdict(set)
        word_len = len(beginWord)
        word_set = set(wordList)
        for word in wordList:
            for i in range(word_len):
                ind_ch_dict[i].add(word[i])
        
        q = deque([(beginWord, 0)])

        while q:
            curr_word, curr_transformation = q.popleft()
            if curr_word == endWord:
                return curr_transformation + 1
            for i in range(word_len):
                for ch in ind_ch_dict[i]:
                    new_word = curr_word[:i] + ch + curr_word[i+1:]
                    if new_word in word_set:
                        q.append((new_word, curr_transformation+1))
                        word_set.remove(new_word)
        return 0