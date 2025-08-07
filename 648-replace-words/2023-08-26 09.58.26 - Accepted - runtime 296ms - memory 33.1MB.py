class Solution(object):
  def replaceWords(self, dictionary, sentence):
    sarray = sentence.split()
    for root in dictionary:
      for successor in sarray:
        if root in successor[0:len(root)]:
          sarray[sarray.index(successor)] = root
    return ' '.join(sarray)


s = Solution()
print(s.replaceWords(dictionary = ["a","b","c"], sentence = "aadsfasf absbs bbab cadsfafs"))
# ['the', 'cattle', 'was', 'rattled', 'by', 'the', 'battery']
