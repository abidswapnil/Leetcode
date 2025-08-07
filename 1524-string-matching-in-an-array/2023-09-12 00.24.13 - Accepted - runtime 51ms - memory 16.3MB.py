class Solution:
  def stringMatching(self, words: list[str]) -> list[str]:
    stack = []
    
    for i in range(len(words)):
      temp = words[i]
      words.remove(temp)
      for w in words:
        if temp in w:
          stack.append(temp)
          break
      words.insert(i, temp)
    return stack

s = Solution()
print(s.stringMatching(words = ["leetcode","et","code"]))