#求最大公因數
#輾轉相除法(歐基里德原理)
data = list(map(int, input("輸入兩數:").split()))

data = sorted(data) #不必要，因為在迴圈裡會自動交換，放這邊只是好理解
divisor=data[0]
dividend=data[1]
r=1
while 1:
    r=dividend%divisor
    print(dividend,divisor,r)
    dividend=divisor
    divisor=r
    if r == 0:
        print("餘數為",r)
        break
print("最大公因數為",dividend)