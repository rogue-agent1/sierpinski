#!/usr/bin/env python3
"""sierpinski - Sierpinski triangle and carpet generators."""
import sys
def triangle(n):
    size=2**n;rows=[]
    for y in range(size):
        row=""
        for x in range(size):row+=" " if x&y else "█"
        rows.append(row)
    return rows
def carpet(n):
    if n==0:return[["█"]]
    prev=carpet(n-1);size=len(prev)
    grid=[[" "]*(size*3) for _ in range(size*3)]
    for dy in range(3):
        for dx in range(3):
            if dy==1 and dx==1:continue
            for y in range(size):
                for x in range(size):grid[dy*size+y][dx*size+x]=prev[y][x]
    return grid
if __name__=="__main__":
    shape=sys.argv[1] if len(sys.argv)>1 else "triangle"
    n=int(sys.argv[2]) if len(sys.argv)>2 else 4
    if shape=="triangle":
        for row in triangle(n):print(row)
    elif shape=="carpet":
        for row in carpet(n):print("".join(row))
