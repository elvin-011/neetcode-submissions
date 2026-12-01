class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            for i in s:
                if s.count(i)==t.count(i):
                    flag=0
                else:
                    flag=1
                    return False
            if flag==0:
                return True
        return False


        