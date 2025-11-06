n=[1,2,3,4,5]
n.insert(1,888)
print(n)

n=[1,2,3,4,5]
n.insert(10,777)
n.insert(-10,999)
print(n)

'''append function insert at end of the list, extend(): to add all items of one list to another list 11.extend(12) - all items present in 12 will be added
 to 11'''


order1=["Chicken","Mutton","Fish"]
order2=["RC","KF","FO"]
order1.extend(order2)
print(order1)


order=["Chicken","Mutton","Fish"]
order.extend("Mushroom")
print(order)

n=[10,20,30,40]
print(n.pop())
print(n.pop())
print(n)


n=[10,20,30,40,50]
print(n.pop())
n1=[10,20,30,40]
n1.reverse()
print(n1)

n=[20,5,15,10,0]
n.sort()
print(n)

s=["DOG","BANANA","CAT","DOGESH"]
s.sort(reverse=True)
print(s)

a=[10,20,30]
b=[40,50,60]
c=a+b
print(c)


a=["dog","apple","cat"]
b=["dog","apple","cat"]
c=["Dog","Apple","Cat"]
print(a==b)
print(a==c)
print(a!=b)

'''n=[10,20,30,40]
print(10 in n)
print(10 not in n)
print(50 in n)
print(50 not in n)'''

n=[10,20,30,40]
print(10 in n)
print(10 not in n)
print(50 in n)
print(50 not in n)
n.clear()
print(n)

#-nested list#
n=[[10,20,30],[40,50,60],[70,80,90]]
print(n)
print("Elements by Row wise:")
for r in n:
    print(r)
print("Elements by matrix style:")
for i in range(len(n)):
   for j in range(len(n[i])):
       print(n[i][j],end=' ')
   print()

t=(10)
print(t)
print(type(t))

t=(10,)
print(t)
print(type(t))


#which of the following are valid tuples?
#t=()
#t=10,20,30,40
#t=10
#t=10,
#t=(10)
#t=(10,)
#t=(10,20,30,40)

t=(10,20,30,40,50,60)
print(t[2:5])
print(t[2:100])
print(t[::2])

t=(10,20,30,40)
print(len(t))


t1=(40,10,30,20)
t1=sorted(t)
print(t1)
print(t)

















