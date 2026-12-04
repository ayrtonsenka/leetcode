class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        x = str(x)
        jeste = True
        for i in range(0, len(x)-1):
            if(x[i] != x[len(x)-1-i]):
                jeste = False
        return jeste
        