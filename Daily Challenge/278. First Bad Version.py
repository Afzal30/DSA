# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:

        def helper(s,e):
            #print(s,e)
            if s>=e:
               # print(s,e , "return")
                return s
            mid = (s+e)//2
            #print("mid : ", mid)
            if isBadVersion(mid):

                return helper(s,mid)
            else:
                return helper(mid+1,e)

        ans = helper(0,n)
        print("ans ", ans)
        return ans



        
