import random
from fast_power import power

def miller_rabin(n,k=40):
    # 排除特例
    if n <= 1:
        return False
    if n <= 3: # 若 n=3，選基數 a 時，下限 2 大於 n-2 = 1 ，會導致 random.randint() 報錯
        return True
    if n % 2 == 0:
        return False
    
    # 將 n-1 拆成 2^s * d
    s = 0
    d = n-1
    while d % 2 == 0:
        d = d // 2
        s = s + 1
    
    # 測試 k 次
    for _ in range(k):
        a = random.randint(2,n-2) #在 2 ~ n-2 間隨機選擇基數
        x = power(a,d,n) # X0
        if x == 1 or x == n-1:
            continue # 第一次就通過，直接換基數進行下一輪測試
        
        # 進行 s-1 次平方
        for _ in range(s-1):
            x = power(x, 2, n)
            if x == n-1: # 找到 -1 (1 的平凡平方根)，確保後面的平方符合費馬小定理，且未違反平方根性質
                break # 通過測試
        else:
            return False
    return True

