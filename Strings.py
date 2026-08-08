#Q Valid Palindrome (leetcode 125)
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


#Q Valid Anagram (leetcode 242)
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

#Q Reverse String (leetcode 344)
def reverseString(self, s: List[str]) -> None:
  n=len(s)
  left=0
  right=n-1
  while left<right:
    s[right],s[left]=s[left],s[right]
    left+=1
    right-=1



#Q First Unique Character in a String (leetcode 387)
def firstUniqChar(self, s: str) -> int:
   count={}
   for i in s:
     if i in count:
       count[i]+=1
     else:
       count[i]=1
        
   for key,val in count.items():
      if val==1:
        return s.index(key)

    return -1
