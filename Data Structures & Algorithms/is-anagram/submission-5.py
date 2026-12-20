class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Anagrams are same length
        if len(s) != len(t): 
            return False

        # a list to track total appearance of each letter
        myAlphabet = [0]*26 

        for i in range(len(s)):
            myAlphabet[ord(s[i]) - ord("a")] -= 1
            myAlphabet[ord(t[i]) - ord("a")] += 1
        
        for i in myAlphabet:
            if i != 0:
                return False
        
        return True

        