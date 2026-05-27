#九九乘法表
#i表示行数
i = 1
while i <= 9:
    #j表示列数
    j = 1
    while j <= i:
        print(f"{j}*{i}={i * j}\t", end="")
        j += 1
    print()
    i+=1
