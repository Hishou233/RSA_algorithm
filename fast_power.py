def power(base, exp, mod):
    """
    從右到左二位演算法 (Right-to-left Binary Method)
    公式: res = (base ^ exp) % mod
    
    Args:
        base (int): 底數
        exp (int): 指數
        mod (int): 模數

    Returns:
        int: 計算後的結果 (base^exp) % mod

    Example:
        # RSA 加密: c = m^e mod N
        c = power(m, e, N)
        # RSA 解密: m = c^d mod N
        m = power(c, d, N)
    """
    res = 1
    base = base % mod 
    while exp > 0: # 直到指數位元=0
        if exp % 2 == 1: # 轉換成二進位制，辨別 1 和 0
            res = (res * base) % mod # 若是 1，就累計該次冪次
        base = (base * base) % mod
        exp = exp // 2 # 位元右移，檢查下一個位數
    return res

# ===================================================
# 個人總結:
# 同餘定理允許先取模再進行運算，避免運算過程數字變得太大，所以每一步都會取模
# 1. 把指數轉換成二進位制，如果是1，就把當前的 base 的指數加到累積的指數上(也就是乘上 base)
# 2. 每次迴圈中，將 base 平方，使得指數變成兩倍 2^n -> 2^(n+1)
# 3. 將指數 exp 不斷進行位元右移(刪除最右邊的數，因為是二進位所以除以2)，直到指數位元變為 0
# res 即為 (base^exp) % mod 的結果
# ===================================================