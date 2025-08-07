word = []
class Solution(object):
  def lengthOfLastWord(self, s):
    res = s.split(" ")
    for i in res:
      if i != '':
        word.append(i)
    return len(word[-1])

answer = Solution()
print(answer.lengthOfLastWord("   fly me   to   the moon  "))