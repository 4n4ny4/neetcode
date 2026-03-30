class StringIterator:
    def get_digit(self, i):
        digit = ""
        while i < len(self.compressedString) and self.compressedString[i].isdigit():
            digit += self.compressedString[i]
            i += 1
        return int(digit), i

    def __init__(self, compressedString: str):
        self.compressedString = compressedString
        self.char = self.compressedString[0]
        digit = ""
        self.digit, self.ptr = self.get_digit(1)

    def next(self) -> str:
        if self.digit > 0:
            self.digit -= 1
            return self.char
        if self.ptr < len(self.compressedString):
            self.char = self.compressedString[self.ptr]
            self.digit, self.ptr = self.get_digit(self.ptr + 1)
            self.digit -= 1
            return self.char
        else:
            return " "     

    def hasNext(self) -> bool:
        return self.ptr != len(self.compressedString)
        


# Your StringIterator object will be instantiated and called as such:
# obj = StringIterator(compressedString)
# param_1 = obj.next()
# param_2 = obj.hasNext()
