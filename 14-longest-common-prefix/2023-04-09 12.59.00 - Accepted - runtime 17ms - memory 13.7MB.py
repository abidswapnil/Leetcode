class Solution(object):
  def longestCommonPrefix(self, strs):

    prefix = ""
    for letter in zip(*strs):
      if(len(set(letter))) == 1:
        prefix += letter[0]
      else:
        break
    return prefix

answer = Solution()
print(answer.longestCommonPrefix(["flower","flow","flight"]))