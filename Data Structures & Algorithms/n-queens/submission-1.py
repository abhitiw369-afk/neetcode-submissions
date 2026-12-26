class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col=set()
        posD=set()
        negD=set()
        res=[]
        board=[["."]*n for i in range(n)] #clean way to create entire grid

        def dfs(r):
            if r==n:
                copy=["".join(r) for r in board]#....->.Q..
                res.append(copy)
                return
            for c in range(n):
                if c in col or (r+c) in posD or (r-c) in negD:
                    continue
                col.add(c)
                posD.add(r+c)
                negD.add(r-c)
                board[r][c]="Q"

                dfs(r+1)

                col.remove(c)
                posD.remove(r+c)
                negD.remove(r-c)
                board[r][c]="."
        dfs(0)
        return res

