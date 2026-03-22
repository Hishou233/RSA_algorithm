# 擴展歐幾里得演算法
def egcd(a,b):
    """計算最大公因數和貝祖數"""
    quotients = []
    while b != 0:
        quotients.append(a//b)
        a, b = b, a % b # 同步更新 a 和 b
    quotients.pop()
    quotients.reverse()
    x,y = 0,1
    for q in quotients:
        x,y = y, x - q * y # 寫在同一行 -> 同步賦值
    return a, x, y


# ===================================================
# 個人總結:
# 輾轉相除法是向下操作，而擴充歐幾里德是逆向回推，把 gcd 變成由原本兩數a、b線性組成
# 在歐幾里得演算法時向下算，已知 gcd 和過程中產生的所有商
# 現在想從底層 gcd*1+0*0=gcd，回推到最頂層 ax+by=gcd
# 從下層回推上層：
# 1. 假設第二層式子的係數是 x1、y1
#   -> b*x1+(a mod b)*y1
# 2. a mod b = a - q * b ，代入上式
# 3. 整理後得到頂層式子 a * y1 + b * ( x1 - q * y1 )= gcd
# 4. 對照 ax+by=gcd
#   -> 上層=下層
#       x = y1
#       y = x1 - q * y1
# ===================================================
def egcd_demo():
    a, b = map(int, input("輸入兩數:").split())
    quotients = []
    history_ab = []
    a0,b0=a,b
    
    #歐基里德演算法
    while b != 0:
        history_ab.append([a, b])
        quotients.append(a // b)
        a, b = b, a % b # 同步更新 a 和 b
    print(f"餘數為 {b} -> 最大公因數是 {a}")
    
    #處理商數列表
    quotients.pop()
    quotients.reverse()
    history_ab.pop()
    history_ab.reverse()
    print("商數列表:", quotients)
    print("臨時a、b列表:", history_ab)
    x,y = 0,1
    count = 0
    for q, (ai, bi) in zip(quotients, history_ab):
        count += 1
        x,y = y, x - q * y #寫在同一行->同步賦值
        print(f"處理第{count}個商數 {q} -> 驗證: {ai} * ({x}) + {bi} * ({y}) = {ai*x + bi*y}")
    print(f"最終結果：{a0} * ({x}) + {b0} * ({y}) = {a0*x + b0*y}")
    return a, x, y

if __name__ == "__main__":
    print("正在測試 EGCD 函式...")
    egcd_demo()