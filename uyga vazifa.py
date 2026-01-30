# ____________________UYGA VAZIFA_____________
# --------------1-MASALA----------
# class mahsulot:
#     def __init__(self,m,n,miq):
#         self.mahsulot = m
#         self.narx = n
#         self.miqdor = miq

#     def sotib_ol(self,miq):
#         if miq <= self.miqdor:
#             self.miqdor -= miq
#         else:
#             print("Yetarli mahsulot yo'q")

#     def qolgan_miqdor(self):
#         return self.miqdor

# olma = mahsulot("olma",5000,10)

# olma.sotib_ol(3)
# olma.sotib_ol(2)

# print(olma.qolgan_miqdor())

# --------------2-MASALA----------

# class Kitob:
#     def __init__(self,n,m,s):
#         self.nomi = n
#         self.muallif = m
#         self.son = s

#     def qisqacha(self):
#         return self.nomi , self.muallif
#     def katta_kitobmi(self):
#         return self.son >= 300
            
# a=Kitob("Ufq","Said Ahmad", 340)
# print(a.qisqacha())    
# print(a.katta_kitobmi())              


# --------------3-MASALA----------
# class Avtomobil:
#     def __init__(self,m,y,t):
#         self.model = m
#         self.yil = y
#         self.tezlik = t
#     def tezlashtir(self):
#         self.tezlik += 10 

#     def sekinlashtir(self):
#         self.tezlik -= 10 

#     def info(self):
#         print(f"Model: {self.model}, Yil: {self.yil} , Tezlik : {self.tezlik}")

# a = Avtomobil("Cherry", 2019,220)
# a.tezlashtir()
# a.tezlashtir()
# a.tezlashtir()
# a.sekinlashtir()
# a.info()

# --------------4-MASALA----------
# class bankHisob:
#     def __init__(self,ism):
#         self.ism = ism
#         self.balans = 0

#     def deposit(self,summa):
#         self.balans += summa

#     def yechib_ol(self,summa):
#         if self.balans >= summa:
#             self.balans -= summa
#         else:
#             print(f"Xatolik: balans yetarli emas ! Hozirgi balans: {self.balans}")

#     def hisob(self):
#         return self.balans


# a = bankHisob("Aynur")
# a.deposit(1000)
# a.yechib_ol(400)
# print(a.hisob())

# # --------------5-MASALA----------
# import math
# class uchburchak:
#     def __init__(self,a,b,c):
#         self.a = a
#         self.b = b
#         self.c = c

#     def perimetr(self):
#         return self.a + self.b + self.c

#     def maydon(self):
#         p = self.perimetr() /2
#         return math.sqrt(p*(p-self.a)*(p-self.b)*(p-self.c))

# u = uchburchak(3,4,5)

# print("Perimetr:", u.perimetr())
# print("Maydon:",u.maydon())

# --------------6-MASALA----------
# class kurs:
#     def __init__(self,nomi,davomiylik):
#         self.nomi = nomi 
#         self.davomiylik = davomiylik
#         self.talabalar = []

#     def talaba_qushish(self,ism):
#         self.talabalar.append(ism)

#     def talabalar_soni(self):
#         return len(self.talabalar)       

# k = kurs("Foundation", "4 oy")

# k.talaba_qushish("Dina")
# k.talaba_qushish("Aynura")
# k.talaba_qushish("Laylo")

# print("Talabalar son:", k.talabalar_soni())

# --------------7-MASALA----------
# class kitob:
#     def __init__(self,nomi,muallif):
#         self.nomi = nomi
#         self.muallif = muallif

# class kutubxona:
#     def __init__(self):
#         self.kitoblar = []

#     def kitob_qushish(self, kitob):
#         self.kitoblar.append(kitob)

#     def qidirish(self,nom):
#         for i in self.kitoblar:
#             if i.nomi == nom:
#                 return f"Topildi:{i.nomi},Muallif: {i.muallif}"
#         return "Bunday kitob topilmadi "

# k1 = kitob("O'tkan Kunlar", "Abdulla Qodiriy")
# k2 = kitob("Alpomish", "Xalq o'gzaki ijodi")
# k3 = kitob("Ufq", "Said Ahmad")

# kutubxona = kutubxona()

# kutubxona.kitob_qushish(k1)
# kutubxona.kitob_qushish(k2)
# kutubxona.kitob_qushish(k3)

# print(kutubxona.qidirish("Alpomish"))