class palindromeChecker:
    def __init__(self, number):
        self.number = number

    def isPalindrome(self):
        
        if self.number < 0 :
            return False
        
        s = list(str(self.number))
        return s == s[::-1]

#object
checker = palindromeChecker(121)
print(checker.isPalindrome())

#object2
checker2 = palindromeChecker(900)
print(checker.isPalindrome())
