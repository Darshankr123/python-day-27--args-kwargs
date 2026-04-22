# def my_func(a=1,b=2,c=3):
#     print(a,b,c)
#
# my_func(c=4)

# *args

# def my_function(*args):
#     for n in args:
#         print(n*2)
#
# my_function(1,2,3,4,5,6)

# def add(*args):
#     sum = 0
#     for n in args:
#         sum+=n
#     print(sum)
#
# add(1,2,3,4,5,6)

# **kwargs

def my_function(n,**kwargs):
    n+=kwargs['add']
    n*=kwargs['multiply']

    print(n)


my_function(2,add=3,multiply=5)