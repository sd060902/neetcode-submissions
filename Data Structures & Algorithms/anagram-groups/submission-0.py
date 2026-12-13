class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramList = {}
        
        for k in strs:

            key = "".join(sorted(k))

            if key not in anagramList:
                anagramList[key] = []
            
            anagramList[key].append(k)
        
        return list(anagramList.values())

            