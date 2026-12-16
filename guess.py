import random

# 1. สุ่มเลข 1-100 เก็บไว้ในตัวแปร secret
# 2. สร้างตัวแปร tries = 0 ไว้นับจำนวนครั้ง

# 3. วนลูปไม่หยุด
#    3.1 ถามผู้เล่นให้ทายเลข (อย่าลืม int)
#    3.2 บวก tries เพิ่ม 1
#    3.3 ถ้าทายมากกว่า secret → พิมพ์ "สูงไป"
#    3.4 ถ้าน้อยกว่า → พิมพ์ "ต่ำไป"
#    3.5 ถ้าถูก → พิมพ์ "ถูกต้อง! ใช้ไป ... ครั้ง" แล้วออกจากลูป

secret = random.randint(1, 100)
tries = 0
while True:
    guess = int(input("ทายเลข 1-100: "))
    tries += 1
    if guess > secret:
        print("สูงไป")
    elif guess < secret:
        print("ต่ำไป")
    else:
        print(f"ถูกต้อง! ใช้ไป {tries} ครั้ง")
        break
    tries = 5
print("ใช้ไป {tries} ครั้ง")
print(f"ใช้ไป {tries} ครั้ง")