class Solution(object):
  def uniqueMorseRepresentations(self, words):
    morse_word=[]
    type_count = 0
    morse_code = {
      'a': '.-', 'b': '-...', 'c': '-.-.', 'd': '-..', 'e': '.',
      'f': '..-.', 'g': '--.', 'h': '....', 'i': '..', 'j': '.---',
      'k': '-.-', 'l': '.-..', 'm': '--', 'n': '-.', 'o': '---',
      'p': '.--.', 'q': '--.-', 'r': '.-.', 's': '...', 't': '-',
      'u': '..-', 'v': '...-', 'w': '.--', 'x': '-..-', 'y': '-.--',
      'z': '--..',
    }

    for w in words:
      if ''.join([morse_code[x] for x in w]) not in morse_word:
        type_count += 1
      morse_word.append(''.join([morse_code[x] for x in w]))
    return type_count


s = Solution()
print(s.uniqueMorseRepresentations(words = ["a"]))
