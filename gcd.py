# 利用歐幾里得演算法(輾轉相除法)
def gcd(a, b):
    """計算兩數之最大公因數"""
    while b != 0:
        a, b = b, a % b  # 同步更新 a, b
    return a  # if b == 0 : a = gcd(a, b)


# ===================================================
# 個人總結:
# 不斷更新被除數變成除數、除數變成餘數
# -> 比較過程的被除數和除數不斷減小
# 當餘數等於 0 時，除數=兩數的最大公因數
# ===================================================
def gcd_demo():
    data = list(map(int, input("輸入兩數:").split()))

    data = sorted(data) # 不必要，因為在迴圈裡會自動交換，放這邊只是好理解
    divisor=data[0]
    dividend=data[1]
    r=1
    while 1:
        r=dividend%divisor
        print(f"{dividend} mod {divisor} = {r}")
        if r == 0:
            break
        dividend=divisor
        divisor=r
    print("最大公因數為",divisor)
    
if __name__ == "__main__":
    print("正在測試 GCD 函式...")
    gcd_demo()