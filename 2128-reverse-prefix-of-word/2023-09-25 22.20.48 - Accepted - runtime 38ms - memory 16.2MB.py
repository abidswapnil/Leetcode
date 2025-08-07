class Solution:
  def reversePrefix(self, word: str, ch: str) -> str:
    for i in range(len(word)):
      if word[i] == ch:
        reversed = word[:i+1][::-1]
        return reversed + word[i+1:]
    return word
