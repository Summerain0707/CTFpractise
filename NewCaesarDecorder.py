import string
abc = string.ascii_lowercase[:16]
LOWERCASE = ord("a")

def unshift(text, k):
    res = ""
    for t in text:
        t1 = ord(t) - LOWERCASE
        t2 = ord(k) - LOWERCASE
        res += abc[(t1 - t2) % len(abc)]
    return res

def b16_decode(encoded):
    plain = ""
    for i in range(0, len(encoded), 2):
        hi = abc.index(encoded[i])     
        lo = abc.index(encoded[i + 1]) 
        binary = (hi << 4) | lo
        plain += chr(binary)
    return plain

def decode(cipher, key):
    b16 = unshift(cipher, key)
    return b16_decode(b16)

cipher = "apbopjbobpnjpjnmnnnmnlnbamnpnononpnaaaamnlnkapndnkncamnpapncnbannaapncndnlnpna"

for k in abc:   # 爆破 key
    try:
        print(f"key={k} => {decode(cipher, k)}")
    except Exception as e:
        print(f"key={k} 解碼失敗: {e}")
