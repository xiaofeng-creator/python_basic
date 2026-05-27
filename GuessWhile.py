#用while循环猜数字
import random
num_random = random.randint(1,100)
print(num_random)
num_guess =int(input("请输入数字"))
sum = 1
while num_guess != num_random :
    if num_guess > num_random:
        print("大了")
        num_guess = int(input("请输入数字"))
    else:
        print("小了")
        num_guess = int(input("请输入数字"))
    sum += 1
print(f"猜对了,一共猜了{sum}次。")


