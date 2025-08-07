class Solution:
  def toGoatLatin(self, sentence: str) -> str:
    
    list = sentence.split()
    vowels = ['a', 'e', 'i', 'o', 'u']
    latin = []
    for i in range(len(list)):
      first_char = list[i][0]
      
      if first_char.lower() in vowels:
        latin.append(list[i] + 'ma' + 'a' * (i + 1))
      else:
        latin.append(list[i].removeprefix(first_char) + first_char + 'ma' +'a' * (i + 1))
      
      
    return ' '.join(latin)


s = Solution()
print(s.toGoatLatin(sentence="I speak Goat Latin"))
