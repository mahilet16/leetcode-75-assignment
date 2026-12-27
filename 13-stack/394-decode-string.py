class Solution(object):
    def decodeString(self, s):
        stack = []
        number = 0
        result = ""

        for char in s:
            if char.isdigit():
                number = number * 10 + int(char)

            elif char == "[":
                stack.append(result)
                stack.append(number)
                result = ""
                number = 0

            elif char == "]":
                repeat = stack.pop()
                previous = stack.pop()
                result = previous + result * repeat

            else:
                result += char

        return result