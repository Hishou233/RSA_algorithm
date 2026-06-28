import time
import matplotlib.pyplot as plt
import matplotlib as mpl
from rsa_core import RSAContext
mpl.rcParams['font.family'] = 'Microsoft JhengHei'
mpl.rcParams['axes.unicode_minus'] = False  # 修正設定中文字體後，負號變亂碼的問題(雖然不影響目前程式)

TEST_TEXT = """
RSA Algorithm Performance Test Data
=========================================
[英文測試區塊]
Cryptography is the study of how to achieve secure communication.
The RSA encryption algorithm is currently the most influential public-key encryption algorithm and is widely used for secure data transmission.
It is resistant to all known cryptographic attacks to date.
In this cryptographic system, the encryption key is public and different from the secret decryption key. (Asymmetric encryption)

[中文測試區塊]
密碼學是研究如何實現安全通訊的技術。
RSA 加密演算法是目前最有影響力的公鑰加密演算法，廣泛用於安全資料傳輸。
它能夠抵抗到目前為止已知的所有密碼攻擊。
在這種密碼系統中，加密金鑰是公開的，並且與保密的解密金鑰不同。（非對稱式加密）

[重複結構測試]
0123456789 ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz
Learning RSA is driving me crazy! Learning RSA is driving me crazy!
Learning RSA is driving me crazy! Learning RSA is driving me crazy!
Learning RSA is driving me crazy! Learning RSA is driving me crazy!

[結尾]
The quick brown fox jumps over the lazy dog.
End of test buffer.
"""

repeat = 10

# 把文本拆段進行效能測試
def benchmark_rsa():
    bit_sizes = [128, 256, 512, 1024, 2048] # 要測試的五種金鑰長度
    data_bytes = TEST_TEXT.encode('utf-8')

    results_enc = []
    results_dec = []
    chunk_counts = []

    print(f"資料量: {len(data_bytes)} bytes，每個 bit size 重複 {repeat} 次\n")
    for bits in bit_sizes:
        print(f"--- {bits} bits ---")
        print(f"  {'Run':>4} | {'Chunks':>8} | {'Enc Time (s)':>12} | {'Dec Time (s)':>12} | {'Correct':>8}")
        print(f"  " + "-" * 55)

        enc_times = []
        dec_times = []

        for run in range(1, repeat + 1): # 重複測試10次，取得平均值
            rsa = RSAContext(bits)

            # 加密耗時
            t0 = time.perf_counter()
            cipher_blocks = rsa.encrypt_auto_chunks(TEST_TEXT)
            enc_time = time.perf_counter() - t0

            # 解密耗時
            t0 = time.perf_counter()
            recovered = rsa.decrypt_auto_chunks(cipher_blocks)
            dec_time = time.perf_counter() - t0

            correct = (recovered == TEST_TEXT) # 比對解密後是否和原文一致
            
            # 計算這次產生了幾個 chunk
            num_chunks = len(cipher_blocks)
            enc_times.append(enc_time)
            dec_times.append(dec_time)

            print(f"  {run:4d} | {num_chunks:8d} | {enc_time:12.4f} | {dec_time:12.4f} | {'✓' if correct else '✗':>8}") # :12.4f 表示佔 12 字元寬、小數點後 4 位

        avg_enc = sum(enc_times) / repeat
        avg_dec = sum(dec_times) / repeat
        print(f"  {'avg':>4} | {'':>8} | {avg_enc:12.4f} | {avg_dec:12.4f}\n")
        
        results_enc.append(avg_enc)
        results_dec.append(avg_dec)
        chunk_counts.append(num_chunks)

    _plot(bit_sizes, results_enc, results_dec, chunk_counts, len(data_bytes))

# 以下這段區域使用 AI 生成的程式碼,學習目標是看懂並確保輸出不會跑版。
#=====================================================================================
# 利用 matplotlib 繪製圖表
def _plot(bit_sizes, results_enc, results_dec, chunk_counts, data_len):
    fig, ax = plt.subplots(figsize=(10, 6)) # 建立一張 10x6 英吋的畫布
    # x軸是 bit的大小，y軸有兩條，分別是加密時間和解密時間
    ax.plot(bit_sizes, results_enc, marker='o', label='加密時間', color='steelblue') # marker='o' 圓點
    ax.plot(bit_sizes, results_dec, marker='s', label='解密時間', color='tomato') # marker='s' 方點

    # 在每個點上標註區塊數
    for i, (bits, enc_t, chunks) in enumerate(zip(bit_sizes, results_enc, chunk_counts)): # 把三個列表打包在一起同步迭代（使用 enumerate 就不用再用 counter 自己數）
        ax.annotate(
            f"{chunks} chunks",
            xy=(bits, enc_t),
            xytext=(0, 10), # 文字往上偏移 10 個點
            textcoords="offset points",
            ha='center', # 水平置中
            fontsize=8,
        )

    ax.set_title(f"RSA加密演算法不同金鑰長度之效能分析\n（資料大小:{data_len} bytes，取10次平均）", fontsize=13)
    ax.set_xlabel("金鑰大小 (bits)", fontsize=11)
    ax.set_ylabel("執行時間 (秒)", fontsize=11)
    ax.set_xticks(bit_sizes)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend() # 顯示圖例

    plt.tight_layout() # 自動調整各元素的間距
    out_path = "rsa_performance.png"
    plt.savefig(out_path, dpi=300)
    print(f"\n圖表已存至 {out_path}")
    plt.show()
#=====================================================================================

if __name__ == "__main__":
    benchmark_rsa()