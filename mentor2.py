#lab3
#14
'''n=int(input())
cem=0
j=1
s="3"
for i in range(3,n+1,2):
    cem+=(4/((i-1)*(i)*(i+1)))*j
    s+=str(4)+"/"+str(i-1)+"*"+str(i)+"*"+str(i+1)+"*"+str(j)+" "
    
    j=j*(-1)
print(cem+3)
print(s)'''
#18
'''say=0
for i in range(1,(185//15)+1):
    for j in range(1,(185//17)+1):
        for k in range(1,(185//21)+1):
            if (15*i)+(17*j)+(21*k)==185:
                say+=1
                print(f"15*{i}+17*{j}+21*{k}")
print(say)'''
#lab4
#11
'''a1=0
a2=1
c=0
print(a1)
print(a2)
while c<50:
    c=a1+a2
    a1,a2=a2,c
    print(c)'''
#13
'''a=int(input())
s=int(input("1 ve ya 2 ve ya 3 daxil edin:"))
if s==1:
    cem=0
    while a>0:
      x=a%10
      cem+=x
      a//=10
    print(cem)
elif s==2:
    hasil=1
    while a>0:
        x=a%10
        hasil*=x
        a//=10
    print(hasil)
elif s==3:
    print()
else :
    print("duzgun secim edin!")'''
#lab5
#8
'''def faktorial(n):
    hasil=1
    for i in range(1,n+1):
        hasil*=i
    return hasil
def sade(n):
    s=0
    for i in range(2,n+1):
        if n%i==0:
            s+=1
    return s
a=int(input())
mini=1000
if sade(a)==1:
    print(f"sade ededdir-{a}")
else:
    for i in range(1,a+1):
        if faktorial(i)%a==0:
            k=i
            if k<mini:
                mini=k
    print(mini)'''
#quiz(2)
'''def uzunluq(n):
    say=0
    while n>0:
        say+=1
        n//=10
    if say==1:
     return True
def cemm(a):
    cem=0
    while a>0:
        cem+=a%10
        a//=10
    return cem
a=int(input())
cehd=0
while uzunluq(a)!=True:
    cehd+=1
    a=cemm(a)
    print(a)
print(cehd)'''

'''def say(a):
    say=0
    while a>0:
        a//=10
        say+=1
    return say
a=int(input())
k=say(a)-1
while k>-1:
    x=(a//(10**(k)))%10
    k-=1
    print(x**2)'''


 
            

    
    
        


    
    
    
                
    
    
