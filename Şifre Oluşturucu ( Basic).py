import random
import string
print("___ ŞİFRE ÜRET ___")

while True:
    say1 = int(input(" Şifreniz Kaç Karakter İçersin "))
    if say1 <=3:
        print("En Az 4 Karakter İçermelidir Tekrar Sayı Giriniz")
    else:
        break
    
say2 = say1 // 4

kucuk_hrf = string.ascii_lowercase
buyuk_hrf = string.ascii_uppercase
semboller = string.punctuation
rakamlar = string.digits

tum_karakterler = kucuk_hrf + buyuk_hrf + semboller + rakamlar

sifre = ""
for i in range(say2):
    sifre += random.choice(kucuk_hrf)

for i in range(say2):
    sifre += random.choice(buyuk_hrf)

for i in range(say2):
    sifre += random.choice(semboller)

for i in range(say2):
    sifre += random.choice(rakamlar)
    
while len(sifre) < say1:
    sifre += random.choice(tum_karakterler)

sifre = list(sifre)
random.shuffle(sifre)

yeni_sifre = ""
for e in sifre:
    yeni_sifre += e
    
print(yeni_sifre)