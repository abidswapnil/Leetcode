class Solution(object):
  
  def commonChars(self, words):
    lst = [set(word) for word in words]
    c = []
    output = []
    
    common = None
    for i in range(len(lst)):
      if common is not None:
        common &= lst[i]
      else: common = lst[i]
    
    for char in common:
      for word in words:
        c.append(word.count(char))
      for _ in range(min(c)):
        output.append(char)
      c=[]
    return output
    

s = Solution()
print(s.commonChars(words = ["cool","lock","cook"]))
