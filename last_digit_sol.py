class Solution:
    def getLastDigit(self, a, b):
        if b == "0":
            return 1
        last_digit = int(a[-1])
        patterns = {
            0 : [0],
            1 : [1],
            2 : [2,4,8,6],
            3 : [3,9,7,1],
            4 : [4,6],
            5 : [5],
            6 : [6],
            7 : [7,9,3,1],
            8 : [8,4,2,6],
            9 : [9,1]
        }
        cycle = patterns[last_digit]
        idx = int(b) % len(cycle)
        if idx == 0:
            idx = len(cycle)
        return cycle[idx - 1]

obj = Solution()
s = input()
a, b = s.split()
print(obj.getLastDigit(a, b))
