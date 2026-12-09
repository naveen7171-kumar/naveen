class Solution:
    def reverse(self, x):
        sign = 1
        if x < 0:
            sign = -1
        rev = str(abs(x))[::-1]
        limit = "2147483647"
        if sign == -1:
            limit = "2147483648"
        rev = rev.lstrip("0")
        if len(rev) > 10:
            return 0
        if len(rev) == 10 and rev > limit:
            return 0
        return sign * int(rev or "0")