#猜数字
#生成随机数字
import random
num_random = random.randint(1,10)
print(num_random)
num_input = int(input("请输入数字"))
if num_input == num_random:
    print("猜对了")
elif num_input > num_random:
    print("大了")
    num_input = int(input("请再输入一次数字："))
    if num_input == num_random:
        print("猜对了")
    elif num_input > num_random:
        print("大了")
        num_input = int(input("请再输入一次数字："))
        if num_input == num_random:
            print("猜对了")
        elif num_input > num_random:
            print("大了，不好意思，次数已经达到3次")
        else:
            print("小了，不好意思，次数已经达到3次")
    else :
        print("小了")
        num_input = int(input("请再输入一次数字："))
        if num_input == num_random:
            print("猜对了")
        elif num_input > num_random:
            print("大了，不好意思，次数已经达到3次")
        else:
            print("小了，不好意思，次数已经达到3次")
else :
    print("小了")
    num_input = int(input("请再输入一次数字："))
    if num_input == num_random:
        print("猜对了")
    elif num_input > num_random:
        print("大了")
        num_input = int(input("请再输入一次数字："))
        if num_input == num_random:
            print("猜对了")
        elif num_input > num_random:
            print("大了，不好意思，次数已经达到3次")
        else:
            print("小了，不好意思，次数已经达到3次")
    else:
        print("小了")
        num_input = int(input("请再输入一次数字："))
        if num_input == num_random:
            print("猜对了")
        elif num_input > num_random:
            print("大了，不好意思，次数已经达到3次")
        else:
            print("小了，不好意思，次数已经达到3次")
