from gcd import gcd
from mod_inverse import mod_inverse
from fast_power import power
from generate_prime import generate_prime


class RSAContext:
    def __init__(self, bits=1024):
        self.bits = bits
        self.pub, self.priv = self._generate_keys()
        self.e, self.n = self.pub
        self.d, _ = self.priv

    def _generate_keys(self):
        p = generate_prime(self.bits // 2)
        q = generate_prime(self.bits // 2)
        n = p * q
        phi_N = (p - 1) * (q - 1)
        e = 65537
        if gcd(e, phi_N) != 1:
            e = 3
            while gcd(e, phi_N) != 1: #如果 3 又和 phi_N 重複就用 5、7
                e += 2
        d = mod_inverse(e, phi_N)
        return (e, n), (d, n)

    def encrypt_auto_chunks(self, msg_str: str) -> list[int]:
        """將字串自動拆塊後加密，回傳密文列表"""
        msg_bytes = msg_str.encode('utf-8')
        chunk_size = (self.bits // 8) - 1  # 1 byte = 8 bits，預留 1 byte，確保明文 < n

        cipher_blocks = []
        for i in range(0, len(msg_bytes), chunk_size): # 一次跳一塊chunk
            chunk = msg_bytes[i: i + chunk_size]
            m = int.from_bytes(chunk, byteorder='big') # bytes -> int ， byteorder='big'表示第一個 byte 是最高位
            cipher_blocks.append(power(m, self.e, self.n))

        return cipher_blocks

    def decrypt_auto_chunks(self, cipher_blocks: list[int]) -> str:
        """將密文列表解密還原成字串"""
        decrypted_bytes = bytearray()

        for c in cipher_blocks:
            m = power(c, self.d, self.n)
            chunk_len = (m.bit_length() + 7) // 8 # 超過 8 就進位，計算這個整數需要幾個 byte 才能存得下
            decrypted_bytes.extend(m.to_bytes(chunk_len, byteorder='big')) # int -> bytes

        return decrypted_bytes.decode('utf-8')