class Solution(object):
    def convertToTitle(self, columnNumber):
        """
        :type columnNumber: int
        :rtype: str
        """
        if columnNumber == 0:
            return ""
        else:
            return self.convertToTitle((columnNumber - 1) // 26) + chr(65 + (columnNumber - 1) % 26)
        