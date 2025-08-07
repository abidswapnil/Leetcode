class Solution:
  def numberOfLines(self, widths: list[int], s: str) -> list[int]:
    order = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12,
             'n': 13, 'o': 14, 'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20, 'v': 21, 'w': 22, 'x': 23, 'y': 24,
             'z': 25}
    
    width = 0
    line_Count = 1
    
    for char in s:
      width += widths[order[char]]
      if width > 100:
        line_Count +=1
        width = 0
        width += widths[order[char]]
    
    return [line_Count, width]
    


s = Solution()
print(s.numberOfLines(
  widths=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10],
  s="abcdefghijklmnopqrstuvwxyz"))
