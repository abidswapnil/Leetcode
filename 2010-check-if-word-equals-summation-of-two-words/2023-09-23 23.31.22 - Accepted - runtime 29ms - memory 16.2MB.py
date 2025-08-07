class Solution:
  def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
    firstNumber = int(''.join([str(ord(x)-97) for x in firstWord]))
    secondNumber = int(''.join([str(ord(x) - 97) for x in secondWord]))
    targetNumber = int(''.join([str(ord(x) - 97) for x in targetWord]))
    
    return firstNumber + secondNumber == targetNumber

s = Solution()
print(s.isSumEqual(firstWord = "aaa", secondWord = "a", targetWord = "aab"))