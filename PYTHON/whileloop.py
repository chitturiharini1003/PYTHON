x = 1555
while x<= 10:
    print(x)
    x=x+1
#sum of n natural numbers
n=int(input("enter n value"))
sum,i=0,1
while i<=n:
  sum=sum+i
  i=i+1
print(sum)
#break
for i in range(10):
 if i==7:
  print("processing is enough.. plz break")
  break
print(i)

cart=[10,20,600,60,70]
for item in cart:
 if item>500:
     print("TO PLACE THIS ORDER INSURANCE MUST BE REQUIRED")
     break
 print(item)

#write a program to find howmany students failed
n=[99,40,55,66,78]
for marks in n:
 if marks<40:
     print("FAILED")
     break
print(marks)

#transfer statements
numbers=[10,20,40,50,30]
for n in numbers:
    if n==0:
        print("hey how we divide with zero just skipping it")
        continue
    print("100/{}={}".format(n,100/n))
#creation of list objects
list=[]
print(list)
print(type(list))

#if list contains homogenous element we can sort it but if it contain heterogenous element we cannot sort it

list=eval(input("enter list:"))
print(list)
print(type(list))

l=list(range(0,10,2))
print(l)
print(type(l))
#create a list with split function
s="learning python is very very easy!!!"
l=s.split()
print(l)
print(type(l))
