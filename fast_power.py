def power(base, exp, mod):
    """
    快速冪演算法 (Binary Exponentiation)
    公式: res = (base ^ exp) % mod
    
    Args:
        base (int): 底數 (例如 RSA 中的明文 m 或密文 c)
        exp (int): 指數 (例如 RSA 中的公鑰 e 或私鑰 d)
        mod (int): 模數 (RSA 中的模數 N = p * q)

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
    while exp > 0: # 直到指數為0
        if exp % 2 == 1:
            res = (res * base) % mod
        base = (base * base) % mod
        exp = exp // 2 # 位元右移，檢查下一個位數
    return res

# ===================================================
# 個人總結:
# 把指數表示為二進位，並透過不斷平方底數來計算指數的值，達到快速計算的目的
# 同餘定理允許先取模再進行運算，避免運算過程數字變得太大，所以每一步都會取模
# 1. 將指數 exp 不斷進行位元右移(刪除最右邊的數，因為是二進位所以除以2)，直到指數為 0
# 2. 如果 exp 是 1，把當前 base 的指數加到累積的指數上(也就是乘上 base)
# 3. 每次迴圈中，將 base 平方
# 4. res 即為 (base^exp) % mod 的結果
# ===================================================