class Solution:
    def secondHighest(self, s: str) -> int:
        numeric = {'0','1','2','3','4','5','6','7','8','9'}
        first = float('-inf')
        second = float('-inf')
        for ele in s:
            if ele in numeric:
                if int(ele) == first:
                    continue
                elif int(ele)>first:
                    second = first
                    first = int(ele)
                elif int(ele)>second:
                    second = int(ele)
        return second if second != float('-inf') else -1


        
