class Solution:
  def reorderSpaces(self, text: str) -> str:
    lst = text.split()
    num_space = len(text) - len(''.join(lst))
    num_words = len(lst)
    if num_words == 1 and not num_space:
      return lst.pop()
    elif num_words == 1 and num_space:
      return ''.join(lst)+' '*num_space
    else:
      q = num_space // (num_words - 1)
      r = num_space % (num_words - 1)
      
      return (' ' * q).join(lst) + ' ' * r
    

s = Solution()
print(s.reorderSpaces(text = "  hello  "))