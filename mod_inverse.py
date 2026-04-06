from egcd import egcd
def mod_inverse(e, phi_n):
    """
    計算模反元素
    
    Args:
    e (int): 要求模反元素的數
    phi_n (int): 尤拉函數的值
    
    Returns:
    int: e 的模反元素 d，使得 (d * e) % phi_n == 1
    """
    gcd, d, k = egcd(e, phi_n) # k 和 d 一樣是貝祖數，但在後續不會被利用
    if gcd != 1: # d 存在 ↔ e 和 φ(N) 互質
        raise ValueError("模反元素不存在") # ValueError() -> 類型正確但值不合法
    return d % phi_n # 把 d 轉成正數，因為 egcd 回傳的 d 可能是負數

# ===================================================
# 個人總結:
# e 和 φ(N) 必須互質的原因:
# e*d = 1*(mod φ(N))
# 除法形式: e*d = k*φ(N) + 1
# 移項-> e*d - k*φ(N) = 1
# 根據貝祖定理 ax + by = gcd，此時 gcd(e,φ(N)) = 1 ， e 和 φ(N) 互質
# d 存在 ↔ e 和 φ(N) 互質 (若 e和 φ(N) 不互質，就沒辦法回推 d 是 e 的模反元素)
# (若gcd(e, φ(N)) > 1，則不同的明文可能會對應到相同的密文，這樣就無法確保加密的唯一性和安全性)
# ===================================================