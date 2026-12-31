s = "programming_Is_Fun@2026,Madam!"

s1=s.split("_")
print(s1)

#programming
s2=s1[0]
print(s2)
s3=s1[2].split(",")
print(s3)

#madam!
s4=s3[1]
print(s4)

#programming_Is_Fun@2026
print(s[0:23:1])

#Is
s5=s1[1]
print(s5)

#pormigi_u@06mdm
print(s[0:29:2])

#!madam
s4=s3[1]
print(s4[::-1])

#programming reverse
s2=s1[0]
print(s2[::-1])

#2026
s5=s3[0].split("@")
print(s5)
s6=s5[1]
print(s6)

#mmargo
s6=s[2:8:1]
print(s6[::-1])

#madam
s4=s3[1]
print(s4[0:5:1])

#aM2@FInmgP
s7=s[0::3]
print(s7[::-1])

#gimro
s2=s1[0]
s8=s2[2:11:2]
print(s8[::-1])

#@202pr
s5=s3[0]
print(s5[3:7:1]+s[0:2:1])

#fun@2
s5=s3[0]
print(s5[0:5:1])

#proam!
s2=s1[0]
s4=s3[1]
print(s2[0:3:1]+s4[3:6:1])






