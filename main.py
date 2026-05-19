from math import gcd, sqrt, pi
from statistics import mean
import random

UPPER_BOUND = 1000  #จำนวนสูงสุดที่ใช้ในการสุ่มตัวเลขสองตัวเพื่อคำนวณค่า Pi โดยจะสุ่มตัวเลขในช่วง 0 ถึง UPPER_BOUND
ITTERATIONS = 500  # จำนวนครั้งที่ต้องการสุ่มตัวเลขสองตัวเพื่อคำนวณค่า Pi ในแต่ละครั้ง
RUN_NUMBER_OF_TIMES = 10  # จำนวนครั้งที่ต้องการคำนวณค่า Pi เพื่อหาค่าเฉลี่ยและความผิดพลาด


# ฟังก์ชันที่ใช้ในการสุ่มตัวเลขสองตัว โดยจะสุ่มตัวเลขในช่วง 0 ถึง UPPER_BOUND และส่งกลับเป็นทูเพิลที่ประกอบด้วยตัวเลขสองตัวที่สุ่มได้
def two_numbers():
    yield (random.randint(0, UPPER_BOUND), random.randint(0, UPPER_BOUND))


# คำนวณค่า Pi โดยใช้วิธีการสุ่มตัวเลขสองตัวและตรวจสอบว่ามีตัวหารร่วมมากกว่า 1 หรือไม่ จากนั้นใช้สูตรที่เกี่ยวข้องกับจำนวนคู่ที่เป็น coprime เพื่อประมาณค่า Pi
def calculatePi():
    coprime = 0
    cofactor = 0  # ค่าที่ไม่ใช่ coprime หรือที่มีตัวหารร่วมมากกว่า 1
    for i in range(ITTERATIONS):
        twoNumbers = next(two_numbers())
        gcdTest = gcd(twoNumbers[0], twoNumbers[1])
        if(gcdTest == 1):
            coprime += 1
        else:
            cofactor += 1
    return (sqrt(6/(coprime/ITTERATIONS)))

# ทำการคำนวณค่า Pi หลายๆ ครั้งและเก็บผลลัพธ์ในรายการ piray จากนั้นคำนวณค่าเฉลี่ยของค่าที่ได้จากการคำนวณหลายๆ ครั้งเพื่อให้ได้ค่าที่แม่นยำมากขึ้น และคำนวณความผิดพลาดของค่า Pi ที่ได้จากการคำนวณเทียบกับค่า Pi จริง
piray = [calculatePi() for _ in range(RUN_NUMBER_OF_TIMES)]
calculatedPi = mean(piray)  # หมายถึงการคำนวณค่า Pi โดยใช้ค่าเฉลี่ยของค่าที่ได้จากการคำนวณหลายๆ ครั้ง เพื่อให้ได้ค่าที่แม่นยำมากขึ้น
piError = calculatedPi/pi  # คัวลคำนวณความผิดพลาดของค่า Pi ที่ได้จากการคำนวณเทียบกับค่า Pi จริง

# แสดงผลลัพธ์ของค่า Pi ที่คำนวณได้และความผิดพลาดที่เกิดขึ้น โดยเปรียบเทียบกับค่า Pi จริง และแสดงผลลัพธ์ในรูปแบบที่เข้าใจง่าย
if(piError > 1):
    p = (piError-1)*100
    print("The calculated value of Pi is {:.6f},"
          "this is {:.6f} % above the correct value".format(calculatedPi, p))
elif(piError < 1):
    p = (1-piError)*100
    print("The calculated value of Pi is {:.6f},"
          "this is {:.6f} % below the correct value".format(calculatedPi, p))
else:
    print("Calculated Pi is exacly eaqual to Pi")  
