#Q1 Valid Palindrome (leetcode 125)
def isPalindrome(self, s: str) -> bool:
  cleaned=""
  for char in s:
    if char.isalnum():
      cleaned+=char
  cleaned=cleaned.lower()
  if cleaned==cleaned[::-1]:
    return True
  else:
    return False


#Q2 Valid Anagram (leetcode 242)
def isAnagram(self, s: str, t: str) -> bool:
  if len(s) != len(t):
    return False
  hash_map={}
  for i in s:
    hash_map[i]=hash_map.get(i,0)+1
    
  for i in t:
    hash_map[i]=hash_map.get(i,0)-1
  
  for val in hash_map.values():
    if val!=0:
      return False
        
        return True
