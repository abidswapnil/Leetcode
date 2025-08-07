class Solution:
  def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
    l = len(searchWord)
    lst = sentence.split()
    
    for w in lst:
      if searchWord == w[:l]:
        return lst.index(w)+1
    return -1

s = Solution()
print(s.isPrefixOfWord(sentence = "i love eating burger", searchWord = "burg"))