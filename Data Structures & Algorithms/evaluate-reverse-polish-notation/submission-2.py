class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []

        for items in tokens:
            if items in ["+", "-", "*" ,"/"]:
                right = nums.pop()
                left = nums.pop()
               
            
                if items == "+":
                    nums.append(left + right)
                elif items == "-":
                    nums.append(left - right)
                elif items == "*":
                    nums.append(left * right)
                elif items == "/":
                    nums.append(int(left / right))
            else:
                nums.append(int(items)) 
        return nums[0]
