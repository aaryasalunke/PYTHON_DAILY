# l=[10,"abc",10.3,"10.3",10]
# print(l)
# print(len(l))
# l.insert(0,100)
# l.append(200)
# l.extend([300,400])
# print(l)
# l.extend("aarya")
# print(l)
# print(len(l))

# l=[10,"abc",10.3,"10.3",10]
# l.pop(2)
# print(l)
# l.remove(10)
# l.remove("abc")
# print(l)
# x=l.copy()
# print(x)
# l.clear()
# print(l)

# l=[100,89,["python","java",["10.8",90],"xy"],900]
# print(len(l))
# print(l[2][1])
# print(l[2][2][0][1])

l=[98,["hello","today"],["now","good",["bad",90,"std"]],"easy","new",89]
# day
l1=l[1][1][2::]
print(l1)

#good day
l2=l[2][1]
print(l2,l1)

#dts new 98
l3=l[4]  #new
l4=l[5]  #89
l6=l[2][2][2][::-1]
print(l6,l3,l4)

#now doog dab
l7=l[2][0] # now
l2=l[2][1][::-1] #good
l8=l[2][2][0][::-1]
print(l7,l2,l8)

#98,90,89
l9=l[0]
l10=l[2][2][1]
l11=l[5]
print(l9,l10,l11)

#today now
l12=l[1][1]
l13=l[2][0]
print(l12.upper(),l13.upper())

