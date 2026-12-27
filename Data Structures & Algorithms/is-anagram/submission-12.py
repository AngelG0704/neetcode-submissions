class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        myDict = {}

        for c in s:
            if c in myDict:
                myDict[c] = myDict.get(c)+1
            else:
                myDict[c] = 1
        
        for c in t:
            if c in myDict and (myDict.get(c) != 0):
                myDict[c] = myDict.get(c)-1
            else:
                return False
        
        return True