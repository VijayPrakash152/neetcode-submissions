import string
class Solution:

    def calcFreq(self,word) -> str:
        word_map = {}
        hash_word = ""
        for elem in word:
            if elem in word_map:
                word_map[elem] = word_map[elem] + 1
            else:
                word_map[elem] = 1  

        letters = string.ascii_lowercase
        for elem in letters:
            if elem in word_map:
                hash_word += f"${elem}${word_map[elem]}";
        return hash_word        
        

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = {}
        for elem in strs:
            hash_word = self.calcFreq(elem)
            if hash_word in anagram_map:
                anagram_map[hash_word].append(elem)
            else:
                anagram_map[hash_word] = [elem]

        answer = [anagram_map[x] for x in anagram_map]

        return answer