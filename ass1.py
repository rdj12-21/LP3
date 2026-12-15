def fibo_recursive(n):
    if n <= 1:
        return n
    return fibo_recursive(n-1)+fibo_recursive(n-2)

n = int(input("Enter terms : "))

# for i in range(n):
#     print(fibo_recursive(i) , end = " ")


def fibo_nonrecursive(n):

    a = 0
    b = 1 

    for i in range(n):
        print(a , end= " ")
        c = a + b
        a = b
        b = c

fibo_nonrecursive(n)