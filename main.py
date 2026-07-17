# 1. 1 dan 10 gacha bo‘lgan sonlarni chiqaring
print("1-masala:")
for i in range(1, 11):
    print(i)

# 2. 1 dan 10 gacha bo‘lgan sonlarning kvadratlarini chiqaring
print("\n2-masala:")
for i in range(1, 11):
    print(i ** 2)

# 3. Foydalanuvchi kiritgan sonning ko‘paytma jadvali
print("\n3-masala:")
n = int(input("Son kiriting: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# 4. 1 dan 100 gacha bo‘lgan juft sonlar
print("\n4-masala:")
for i in range(2, 101, 2):
    print(i)

# 5. 1 dan 100 gacha bo‘lgan toq sonlar
print("\n5-masala:")
for i in range(1, 101, 2):
    print(i)

# 6. 1 dan 20 gacha bo‘lgan sonlar yig‘indisi
print("\n6-masala:")
yigindi = 0
for i in range(1, 21):
    yigindi += i
print("Yig'indi =", yigindi)

# 7. 1 dan 10 gacha bo‘lgan sonlar ko‘paytmasi
print("\n7-masala:")
kopaytma = 1
for i in range(1, 11):
    kopaytma *= i
print("Ko'paytma =", kopaytma)

# 8. n ta sonning o‘rtacha qiymati
print("\n8-masala:")
n = int(input("Nechta son kiritasiz? "))
yigindi = 0
for i in range(n):
    son = float(input(f"{i+1}-sonni kiriting: "))
    yigindi += son
print("O'rtacha =", yigindi / n)

# 9. 10 dan 1 gacha teskari tartibda chiqarish
print("\n9-masala:")
for i in range(10, 0, -1):
    print(i)

# 10. 1 dan 50 gacha bo‘lgan 3 ga karrali sonlar
print("\n10-masala:")
for i in range(3, 51, 3):
    print(i)