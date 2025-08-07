class Solution:
  def checkIfPangram(self, sentence: str) -> bool:
    alphs = sorted(set(sentence))
    for i,j in enumerate(alphs):
      if i != ord(j)-97 or len(alphs) != 26: return False
    return True

s = Solution()
print(s.checkIfPangram(sentence = "onrcsnlxckptsxffbyswujpamfltvmdoxovggepknmtacrjkkorjgvgtgaiaudspnpxkwikevmjeephhiyvnoymjwjfopovscbefecnoytjxfwasabwohqujwowmakpyuuqvgfab"))