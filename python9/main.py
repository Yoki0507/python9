#1 topshiriq
son = float(input("Son kiriting: "))
if son>0:
    print("True")
elif son<0:
    print("False")
else:
    print("0")
#2 topshiriq
yosh = int(input("Yoshingizni kiriting: "))
if yosh<7:
    print("Bog‘cha yoshi")
elif yosh<18:
    print("Maktab o‘quvchisi")
elif yosh<25:
    print("Talaba")
else:
    print("Katta yosh")
#3 topshiriq
a=float(input("1sonni kiriting: "))
b=float(input("2sonni kiriting: "))

if a>b:
    print("1son katta")
elif b>a:
    print("2son katta")
else:
    print("teng")
#4 topshiriq
baho = int(input("Bahoni kiriting (1-5): "))

if baho == 5:
    print("A'lo")
elif baho == 4:
    print("Yaxshi")
elif baho == 3:
    print("Qoniqarli")
elif baho == 2:
    print("Juda Yomon")
else:
    print("Noto‘g‘ri baho")
#5 topshiriq
login=input("Login kiriting: ")
parol=input("Parol kiriting: ")
if login=="admin" and parol=="1234":
    print("Xush kelibsiz!")
else:
    print("Login yoki parol notog‘ri")


