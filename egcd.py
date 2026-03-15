# 求最大公因數和貝祖數
# 擴展歐幾里得演算法
def egcd(a,b):
    quotients = []
    while b != 0:
        a, b = b, a % b # 同步更新 a 和 b
        quotients.append(a//b)
    quotients.pop()
    quotients.reverse()
    x,y = 0,1
    for q in quotients:
        x,y = y, x - q * y # 寫在同一行 -> 同步賦值
    return a, x, y


# ===================================================
# 練習
# ---------------------------------------------------
# 歐幾里得演算法是向下操作，而擴充歐幾里得演算法是逆向回推
# 從gcd=ax+by回推上層，假設上層式子的係數是x1、y1
# 上層: b × x1 + ( a mod b ) × y1
# a mod b= a - [a/b] × b ，代入上式
# ax + by = a × y1 + b × ( x1 - [a/b] × y1 )
# 對照: x = y1 ， y = x1 - [a/b] × y1
# ===================================================
def egcd_demo():
    data = list(map(int, input("輸入兩數:").split()))
    quotients = []
    a=data[0]
    b=data[1]
    a1,b1=a,b
    #歐基里德演算法
    while 1:
        r= a % b
        q = a // b
        quotients.append(q)
        print(f"{a} mod {b} = {a % b}")
        if a % b == 0:
            print(f"餘數為 {a % b} -> 最大公因數是 {b}") #因為還沒交換所以是b
            break
        a=b
        b=r
    #處理商數列表
    quotients.pop()
    quotients.reverse()
    print("商數列表:", quotients)
    x,y = 0,1
    count = 0
    for q in quotients:
        count += 1
        x,y = y, x - q * y #寫在同一行->同步賦值
        print(f"處理第{count}個商數 {q} ，得到的係數為: x={x}, y={y}")
    print(f"最終結果：{a1} * ({x}) + {b1} * ({y}) = {a1*x + b1*y}")
egcd_demo()