class Solution(object):
    def gcdOfStrings(self, str1, str2):
        if str1+str2 != str2+str1:
            return ""
        else:
            a=len(str1)
            b=len(str2)
            while(b!=0):
                res=a%b
                a=b
                b=res
                if b==0:
                    break
        return str1[0:a]