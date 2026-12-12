class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        pos = []
        neg = []
        for ele in nums:
            if ele > 0:
                pos.append(ele)
            else:
                neg.append(ele)
        ans = []
        neg_count = 0
        print(pos, neg)
        for i in range(3):
            if pos:
                pos_max = max(pos)
                if neg:
                    neg_min=min(neg)
                    if pos_max  < abs(neg_min):
                        ans.append(neg_min)
                        neg.remove(neg_min)
                        neg_count += 1
                    else:
                        ans.append(pos_max)
                        pos.remove(pos_max)
                else:
                    ans.append(pos_max)
                    pos.remove(pos_max)
            else:
                if neg:
                    neg_min=min(neg)
                    ans.append(neg_min)
                    neg.remove(neg_min)
                    neg_count += 1
        
        print(ans)
        print(neg_count)

        min_ans  = float('inf')
        acutal_ans = 0
        isminneg= False
        for ele in ans:
            if abs(ele) < min_ans:
                min_ans = abs(ele)
                acutal_ans = ele
                if ele <= 0:
                    isminneg = True
                else: 
                    isminneg = False
                print(ele, min_ans, acutal_ans)
                print(isminneg)

        if isminneg and neg_count==1 or neg_count==3:
            ans.remove(acutal_ans)
            ans.append(10**5)
        elif isminneg and neg_count==2:
            ans.remove(acutal_ans)
            ans.append(-10**5)
        elif neg_count==1:
            ans.remove(acutal_ans)
            ans.append(-10**5)
        elif neg_count==2:
            ans.remove(acutal_ans)
            ans.append(10**5)
        else:
            ans.remove(acutal_ans)
            ans.append(10**5)


        return ans[0] * ans[1] * ans[2]


#efective approach
class Solution:
    def maximumProduct(self, nums: List[int]) -> int:

        nums.sort()

        case1 = nums[-1] * nums[-2] * nums[-3]

        case2 = nums[0] * nums[1] * nums[-1]

        return max(case1, case2)







        
