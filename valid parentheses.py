class Solution:
    def isValid(self, s: str) -> bool:
        prev = -1
        
        while prev != len(s):
            prev = len(s)
            s = s.replace("()", "").replace("{}", "").replace("[]", "")
        return s == ""