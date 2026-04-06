import time

from gcd import gcd
from mod_inverse import mod_inverse
from fast_power import power
from generate_prime import generate_prime

def generate_keys(bits=1024):
    p = generate_prime(bits // 2) # p, q 各佔總位數的一半
    q = generate_prime(bits // 2)
    n = p * q
    phi_n = (p - 1) * (q - 1)
    
    e = 65537 
    if gcd(e, phi_n) != 1: # 確保 e 與 phi_n 互質
        e = 3
        if gcd(e, phi_n) != 1:
            e = 17
            
    d = mod_inverse(e, phi_n)
    
    return (e, n), (d, n) # pub, priv

def encrypt(msg, pub):
    e, n = pub
    nums = [ord(c) for c in msg] # ord() -> 將每個字元轉換為對應的 unicode 整數值
    return [power(x, e, n) for x in nums]

def decrypt(cipher, priv):
    d, n = priv
    nums = [power(x, d, n) for x in cipher]
    return ''.join(chr(x) for x in nums) # chr() -> 將整數值轉換回對應的字元

def demo():
    print("--- Demo ---")
    bits = int(input("請輸入金鑰總位元數: "))
    
    start = time.time()
    pub, priv = generate_keys(bits)
    end = time.time()
    
    print(f"金鑰生成耗時: {end - start:.4f} 秒")
    print(f"公鑰: {pub}")


    message = input("\n請輸入要加密的文字: ")
    
    start = time.time()
    cipher = encrypt(message, pub)
    end = time.time()
    print(f"加密耗時: {end - start:.4f} 秒")
    print(f"加密結果 (密文列表): {cipher}")
    
    start = time.time()
    decrypted = decrypt(cipher, priv)
    end = time.time()
    print(f"解密耗時: {end - start:.4f} 秒")
    print(f"解密結果: {decrypted}")

if __name__ == "__main__":
    demo()