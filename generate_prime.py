from miller_rabin import miller_rabin
import random

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def generate_prime(bits):
    while True:
        # 1. 產生隨機數
        p = random.getrandbits(bits)
        p |= (1 << (bits - 1)) | 1 # 確保是該bits範圍內的奇數
        
        # 2. 過濾小質數的倍數
        is_composite = False
        for i in SMALL_PRIMES:
            if p % i == 0 and p > i:
                is_composite = True
                break
        if is_composite: continue # 是小質數的倍數 -> 產生下一個隨機數
        
        # 3. Miller-Rabin 檢定
        if miller_rabin(p):
            return p

# ===================================================
# 筆記:
# p |= (1 << (bits - 1)) | 1 的意義:
#   | 位元 OR (只要此位有一個是1就是1) 
#   1 << (bits - 1) 把 1 往左移 (bits-1) 個位元 
#       -> 把最高位設置成 1 -> 確保最高位不是 0，確實是要求的位數
#   | 1 把最低位元設為 1 -> 確保是奇數
# ---------------------------------------------------
# e.g. p 原本隨機生成為 5，但我們要 4-bits
#  0101
#| 1001 # 給予頭尾是1的遮罩
# ------
#  1101  = 13
# ===================================================