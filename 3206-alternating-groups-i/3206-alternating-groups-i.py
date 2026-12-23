class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        c=0
        n=len(colors)
        for i in range(n):
            if colors[i-1]!=colors[i] and colors[i]!=colors[(i+1)%n]:
                c+=1
        return c
        