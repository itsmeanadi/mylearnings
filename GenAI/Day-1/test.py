import numpy as np

def forward_pass(x,W,b,flag):
    ans = W @ x +b
    if(flag):
        ans = np.maximum(0,ans) 

    return ans


def soft(a):
    a = a - np.max(a)
    a = np.exp(a)
    sum = np.sum(a)
    a=a/sum
    return a

flag = True
x = np.array([2, 3, 1])

W1 = np.array([
    [1, -1, 2],
    [2, 0, -1]
])
b1 = np.array([1, -2])
z = forward_pass(x,W1,b1,flag)

W2 = np.array([
    [1, 2],
    [-1, 1],
    [2, -1]
])

b2 = np.array([0, 1, -1])
z2 = forward_pass(z,W2,b2,False)
z2 = soft(z2)

print(z2)
