class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        curr=[]

        def backtrack():

            #base case
            if len(curr)==len(nums):
                res.append(curr.copy())
                return
            
            #explore all numbers
            for n in nums:
                if n not in curr:

                    #choose
                    curr.append(n)

                    #explore
                    backtrack()

                    #backtrack/undo
                    curr.pop()
        backtrack()
        return res



class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]

        def dfs(curr):
            if len(curr)==len(nums):
                res.append(curr.copy())
                return
            for n in nums:
                if n not in curr:
                    curr.append(n)
                    dfs(curr)

                    curr.pop()  
        dfs([])
        return res




class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums)==0:
            return [[]]
        perms=self.permute(nums[1:])
        res=[]
        for p in perms:
            for i in range(len(p)+1):
                p_copy=p.copy()
                p_copy.insert(i,nums[0])
                res.append(p_copy)
        return res











