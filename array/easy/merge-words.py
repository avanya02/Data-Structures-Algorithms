#merge words alternatively

class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        merged_word = []
        i = 0
        while i<len(word1) and i<len(word2):
            merged_word.append(word1[i])
            merged_word.append(word2[i])
            i+=1
        merged_word.extend(word1[i:])
        merged_word.extend(word2[i:])

        return "".join(merged_word)