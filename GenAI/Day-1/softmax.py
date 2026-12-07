import numpy as np 

def soft(a):
    a = a - np.max(a)
    a = np.exp(a)
    sum = np.sum(a)
    a=a/sum
    return a

a = np.array([-2, -1, 0, 1, 2])
print(soft(a))
