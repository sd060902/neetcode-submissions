class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False       
        
        frequency = {}

        for chars in s:
            frequency[chars] = frequency.get(chars,0) + 1
        
        for chars in t:

            if chars not in frequency:
                return False
            
            frequency[chars] -= 1

            if frequency[chars] < 0 :
                return False
        
        return True
