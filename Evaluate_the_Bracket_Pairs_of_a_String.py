class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:

        knowledge = dict(knowledge)

        watch = False
        key = ""
        res = ""
        for char in s:

            if(char == '('):
                watch = True
                
            elif(char == ')'):
                if(key in knowledge):
                    res += knowledge[key]
                else:
                    res += '?'
                watch = False
                key = ""

            elif(watch):
                key += char

            else:
                res += char

        return res

s = "(name)is(age)yearsold"
knowledge = [["name","bob"],["age","two"]]
obj = Solution()
result = obj.evaluate(s, knowledge)
print(result)