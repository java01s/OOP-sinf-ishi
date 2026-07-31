# class salom:
#     def salom(self):
#         print("Hello world")

# ss1=salom()
# ss1.salom()

#-------------------

# class animal:
#     def __init__(self,nom:str,tur:str):
#         self.nom=nom
#         self.tur=tur
#     def info(self):
#         print(f"""Turi: {self.tur}
# Hayvon oti: {self.nom}""")
        
# hay=animal("zebra","sutemuzuvchi")

# hay.info()

#-----------------

# class holagan:
#     def __init__(self,q,w,e,r,t,y,u):
#         self.q=q
#         self.w=w
#         self.e=e
#         self.r=r
#         self.t=t
#         self.y=y
#         self.u=u
#     def bir(self):
#         pass
#     def ikki(self):
#         pass
#     def uch(self):
#         pass
#     def tor(self):
#         pass
#     def besh(self):
#         pass

# kalbosh=holagan(1,2,3,4,5,6,7)

#---------------------------------

# class car:
#     def __init__(self,name:str,year:int,speed:int):
#         self.name=name
#         self.year=year
#         self.speed=speed
#     def start(self):
#         print("moshina start oldi")
#     def stop(self):
#         print("moshina ochdi")
#     def turn_right(self):
#         print("moshina o'ngga qiyildi")
#     def turn_left(self):
#         print("moshina chapka qayildi")
    
# m1=car(input("nomi: "),int(input("yili:")),int(input("tezligi")))
# m5=car(input("nomi: "),int(input("yili:")),float(input("tezligi")))
# m4=car(input("nomi: "),int(input("yili:")),float(input("tezligi")))
# m3=car(input("nomi: "),int(input("yili:")),float(input("tezligi")))
# m2=car(input("nomi: "),int(input("yili:")),float(input("tezligi")))

#----------------------------------------

# class student:
#     def __init__(self,name:str,second_name:str,ball:int):
#         self.name=name
#         self.familiya=second_name
#         self.baho=ball
#     def info(self):
#         print(f'''Ism {self.name}
# Familiya {self.familiya}
# Baho {self.baho}''')

# s1=student(input("ismi: "),input("familiyasi: "),int(input("bahosi: ")))
# s3=student(input("ismi: "),input("familiyasi: "),int(input("bahosi: ")))
# s2=student(input("ismi: "),input("familiyasi: "),int(input("bahosi: ")))

# if s1.baho<s2.baho and s1.baho<s3.baho:
#     s1.info()
# elif s2.baho<s3.baho:
#     s2.info()
# else:
#     s3.info()

#---------------------------------------

# class human:
#     def __init__(self,ism,yosh,familiya):
#         self.ism=ism
#         self.familiya=familiya
#         self.yosh=yosh
#     def full_name(self):
#         new=""
#         new+=self.ism
#         new+=" "
#         new+=self.familiya
#         return new
    
# h=human("ali",17,"valiyev")
# natija=h.full_name()
# print(natija)

#------------------------

# class bino:
#     def __init__(self,height,color):
#         self.balanli=height
#         self.rang=color
#         self.height()
#     def height(self):
#         print(self.rang) if self.balanli>=50 else 0

# b1=bino(45,"ko'k")
# b2=bino(145,"qora")
# b3=bino(55,"qizil")
# b4=bino(12,"baqlajon")
# b5=bino(24,"saru")

#------------------

# class human:
#     def __init__(self,name,age,kasb,boyi,vazni,oilasi):
#         self.name=name
#         self.age=age
#         self.kasb=kasb
#         self.boyi=boyi
#         self.vazni=vazni
#         self.oilasi=oilasi
#     def nameee(self):
#         return self.name
#     def agee(self):
#         return self.age
#     def kasbe(self):
#         return self.kasb
#     def boyie(self):
#         return self.boyi
#     def vaznie(self):
#         return self.vazni
#     def oilasie(self):
#         return self.oilasi

# h1=human("ali",19,"IT",188,70,"yolg'iz")

# natija=h1.agee()
# print(natija)

#-------------------

# class market:
#     def __init__(self,name,price):
#         self.narx=price
#         self.nomi=name
#         self.products = []
#     def addproduct(self):
#         self.products.append({self.nomi:self.narx})
#         print("produkt qo'shildi")
#         print(self.products)
#     def removeproduct(self,nom):
#         if nom not in self.products:
#             print("bunday mahsulot yoq")
#         else:
#             self.products.remove(nom)
#     def getallprice(self):
#         count=0
#         for i in self.products:
#             count+=i.value()
#         print(count)

# pro1=market(input("mahsulot nomi: "),float(input("mahsulot narxi: ")))
# pro1.addproduct()
#--------------------------^
# class Market:
#     def __init__(self, name):
#         self.nomi = name
#         self.products = []

#     def add_product(self, name, price):
#         self.products.append({"nomi": name, "narxi": price})
#         print("mahsulot qo'shildi")

#     def remove_product(self, name):
#         for p in self.products:
#             if p["nomi"] == name:
#                 self.products.remove(p)
#                 print("mahsulot o'chirildi")
#                 return
#         print("bunday mahsulot yo'q")

#     def get_all_price(self):
#         total = sum(p["narxi"] for p in self.products)
#         print(total)
#         return total

# market = Market("Mening do'konim")
# market.add_product("olma", 5000)
# market.add_product("banan", 7000)

# market.get_all_price()
# market.remove_product("olma")
# market.get_all_price()

#------------------------------------


# class student:
#     def __init__(self,name,age,grade):
#         self.name=name
#         self.age=age
#         self.grade=grade
#     def info(self):
#         print(f'''Name: {self.name}
# Age: {self.age}
# Grade: {self.grade}''')
#     def intro(self):
#         self.name=input("Enter students name: ")
#         self.age=int(input("enter student's age: "))
#         self.grade=input("eneter student's grade: ")

# s1=student("Ali",19,2)
# s2=student("Vali",20,3)
# s3=student("Boltavoy",18,1)

# lst=[s1,s2,s3]

# for i in lst:
#     i.info()

#-------------

# class car:
#     def __init__(self,model,color,price):
#         self.model=model
#         self.color=color
#         self.price=price
#     def info(self):
#         print(f"""Model {self.model}
# Color: {self.color}
# Price: {self.price}""")
        
# m1=car("")

#------------------------------------------------
#           ===2-dars===

# class bookstore:
#     def __init__(self,name,age,nomi,price):
#         self.name=name
#         self.age=age
#         self.nomi=nomi
#         self.price=price
#     def info(self):
#         print(f"""kitob nomi: {self.nomi}
# kitob narxi: {self.price}""")
#     def get_price(self):
#         self.price=self.price-(self.price * self.age // 100)
#         self.info()
        
    
# b1=bookstore("Vali",10,"Mehrobdan chayon",10000)
# b1.get_price()

#-------------

# class tranport:
#     def __init__(self,fuel,model,speed):
#         self.fuel=fuel
#         self.model=model
#         self.speed=speed
#     def info(self):
#         print(f"""Model: {self.model}
# Max speed: {self.speed}
# Fuel: {self.speed}""")
        
# t=tranport("metan","yutong",100)
# t.info()

#-------------

# class ppopulation:
#     def __init__(self,name,age,jins):
#         self.name=name
#         self.age=age
#         self.jins=jins
#     def info(self):
#         if self.age>=50 and self.jins.lower()=="f":
#             print(f'Xonim {self.name}')
#         elif self.age>=50 and self.jins.lower()=="m":
#             print(f'Janob {self.name}')
#         else:
#             print(self.name)

# p1=ppopulation("G'ani",51,"m")
# p2=ppopulation("Vali",49,"m")
# p3=ppopulation("Sevara",22,"f")
# p4=ppopulation("Malika",60,"f")
# p5=ppopulation("Ali",31,"m")

# lst=[p1,p2,p3,p4,p5]

# for i in lst:
#     i.info()

#-------------

# class employee:
#     def __init__(self,second,position,salary):
#         self.second=second
#         self.position=position
#         self.salary=salary
#     def __str__(self)->str:
#         return f"""Familiya: {self.second}
# Position: {self.position}
# Salary: {self.salary}"""
    
# e1=employee("Saliyev","Direktor",3000)

# print(e1.__str__())

# #-------------

# class enterprice_employee(employee):
#     def __init__(self, second, position, salary,rating:int):
#         super().__init__(second, position, salary)
#         self.rating=rating
#         if self.rating>100 or self.rating<1:
#             print("error")
#             exit()
#     def salary_up(self):
#         if self.rating>=60 and self.rating<75:
#             print(f"oylik {self.salary*1.2}")
#         elif self.rating>=75 and self.rating<90:
#             print(f"oylik {self.salary*1.4}")
#         elif self.rating>=90:
#             print(f"oylik {self.salary*1.6}")
#         else:
#             print(self.salary)

# e1=enterprice_employee("Saliyev","Direktor",3000,101)
# e1.salary_up()

#-------------

# class person:
#     def __init__(self,name,adress):
#         self.name=name
#         self.adress=adress
#     def get(self):
#         self.name=input("Enter the name: ")
#         self.adress=input("Enter the adress: ")
#     def set_adress(self,new):
#         self.adress=new
#     def info(self):
#         return f"{self.name} ({self.adress})"
    
# class student(person):
#     def __init__(self, name, adress,course,mentor):
#         super().__init__(name, adress)
#         self.course=course
#         self.mentor=mentor
#     def add_course_grade(self,course,grade):
#         self.course=course
#         self.grade=grade



#           ===3-dars===
from random import choice

class menuitem:
    def __init__(self,nomi,turi):
        self.nomi=nomi
        if turi=="ichimlik" or turi=="shirinlik":
            self.turi=turi
        else:
            print("bunday tur yo'q")
        self.restock()

    def serve(self):
        if self.miqdor==0:
            self.restock()
        self.miqdor-=1
        print(f"{self.turi} dan {self.miqdor} ta qoldi")

    def restock(self):
        if self.turi=="ichimlik":
            self.miqdor=20
        elif self.turi=="shirinlik":
            self.miqdor=10

# kofe = menuitem("Kofe", "ichimlik")
# tort = menuitem("Tort", "shirinlik")
# choy = menuitem("Choy", "ichimlik")
# kofe.serve()

class customer(menuitem):

    def __init__(self,nomi,turi,name,item):
        super().__init__(nomi,turi)
        self.name=name
        self.__balance=100
        self.item=item

    def buy(self):
        dct = {"kichik": 10, "o'rta": 20, "katta": 30, "": 0}
        olcham = choice(list(dct.keys()))
        narx = dct[olcham]

        if olcham=="":
            print(f"{self.name} hich nima omadi")

        if narx>self.__balance:
            print("mablag' yetarli emas")
        else:
            self.__balance-=narx

            self.serve()

            print(f"{self.name} {olcham} {self.nomi} ni sotib oldi")

    def  top_up(self):
        self.__balance+=50
        print(f"{self.name} balansi 50 somga to'ldirildi")

    def __str__(self):
        return f"{self.name}ning balansi: {self.__balance}"

    
b=customer("tort","shirinlik","ali","alibobo")
b.buy()
print(b)

#----------------------------------------------------

from random import choice


class oyin:
    def __init__(self,name):
        self.__balance=150
        self.kottakichi={"kotta":50,"o'rtacha":45,"kichkina":35}
        self.name=name
        self.miqdor=0

    def zakaz(self):
        olcham=choice(list(self.kottakichi.keys()))
        narx=self.kottakichi[olcham]

        self.__balance-=narx
        print(f"{self.name} {olcham} narsa oldi")
        self.miqdor+=1
        if self.__balance<=0:
            print(f"{self.name}ni puli tugadi u looser😭")
            return False

p1=oyin("Boltavoy")
p2=oyin("Teshavoy")

while True:
    lst=[p1,p2]
    player=choice(lst)
    lst.remove(player)
    counter=lst[0]
    natija=player.zakaz()
    if natija==False:
        break

if p1.miqdor>p2.miqdor:
    print(f"{p1.name} ko'pro narsa xarid qildi")
else:
    print(f"{p2.name} ko'pro narsa xarid qildi")
