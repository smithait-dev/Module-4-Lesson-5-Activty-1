list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
result=map(lambda x,y:x+y,list1,list2)
print("The result of adding corresponding elements from list1 and list2 is:", list(result))

list3=[1,2,5,2,2,4]
def square(x):
    return x**2
result2=map(square,list3)
print("The result of squaring elements from the list is:", list(result2))
