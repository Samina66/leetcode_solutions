class checkParenthesis:
    def __init__(self, s:str) -> bool:
        self.s=s

    def is_valid_parenthesis(self):
        stack = []

        for ch in self.s:
            if ch == "(":
                stack.append(")")
            elif ch == "[":
                stack.append("]")
            elif ch == "{":
                stack.append("}")
        
            else:
                if len(stack)==0 or stack.pop() != ch:
                    return False
        return len(stack) == 0    

#object
x = "{()}"
checker = checkParenthesis(x)
print(checker.is_valid_parenthesis())
