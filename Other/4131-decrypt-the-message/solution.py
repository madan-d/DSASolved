class Solution:
    def decryptMessage(self, s: str) -> str:
        messages = s.split(" ")
        res = ""
        for i in messages:
            message, encrypt = i.split("#")
            new = ""
            for j in message:
                o=(ord(j)-ord('a')-int(encrypt))%26+ord('a')
                new+=chr(o)
            res+=new+" "
        return res.strip()
