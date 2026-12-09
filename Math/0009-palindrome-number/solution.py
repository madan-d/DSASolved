class Solution:
    def isPalindrome(self, x: int) -> bool:
        string = str(x)
        lstring = list(string)
        lstring.reverse()
        rev = "".join(lstring)
        print(string, rev)
        if string == rev:
            return True
        else:
            return False
