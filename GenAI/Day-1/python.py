import numpy as np 


def forward_pass(x,W,b):
    ans = W @ x +b

    ans = np.maximum(0,ans) 

    return ans

x = np.array([2, 3, 1])

W = np.array([
    [1, -1, 2],
    [2, 0, -1]
])
b = np.array([1, -2])
m = forward_pass(x,W,b)

