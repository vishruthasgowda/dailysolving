class Solution:
    def calculate(self, s: str) -> int:
        
        stack = []
        result = 0
        number = 0
        sign = 1  # 1 means +, -1 means -

        for char in s:
            if char.isdigit():
                number = number * 10 + int(char)

            elif char == '+':
                result += sign * number
                number = 0
                sign = 1

            elif char == '-':
                result += sign * number
                number = 0
                sign = -1

            elif char == '(':
                # push current result and sign, start fresh for the sub-expression
                stack.append(result)
                stack.append(sign)
                result = 0
                sign = 1

            elif char == ')':
                result += sign * number
                number = 0
                # pop sign and previous result, combine
                result *= stack.pop()   # this is the sign before '('
                result += stack.pop()   # this is the result before '('

        result += sign * number
        return result
