class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {']': '[', '}': '{', ')': '('}
        
        for bracket in s:
            if bracket in '[{(':
                stack.append(bracket)
            
            elif bracket in ']})':
                if not stack:
                    return False
                top = stack.pop()
                if top == matching[bracket]:
                    continue
                else:
                    return False


        return len(stack) == 0
            
        