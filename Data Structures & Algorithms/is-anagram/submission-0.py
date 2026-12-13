class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        firstString = "".join(sorted(s))
        secondString = "".join(sorted(t))

        if firstString == secondString:
            return True
        else:
            return False