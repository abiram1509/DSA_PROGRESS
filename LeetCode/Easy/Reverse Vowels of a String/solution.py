class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        str=list(s)
        vowles={'A','E','I','O','U','a','e','i','o','u'}
        i,j=0,len(str)-1
        while i < j:
            if str[i] not in vowles:
                i+=1
            elif str[j] not in vowles:
                j-=1
            else:
                str[i],str[j]=str[j],str[i]
                i+=1
                j-=1
        return "".join(str)        