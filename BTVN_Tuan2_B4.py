import math

def cos_taylor(goc_radian, so_so_hang=10):
    ket_qua = 0.0
    n = 0
    
    while n < so_so_hang:
        so_hang = ((-1) ** n) * (goc_radian ** (2 * n)) / math.factorial(2 * n)
        ket_qua += so_hang
        n += 1
    return ket_qua

goc = float(input("Nhập góc (radian): "))
so_so_hang = int(input("Nhập số số hạng (mặc định 10): ") or 10)

cos_xap_xi = cos_taylor(goc, so_so_hang)
cos_thuc_te = math.cos(goc)

print(f"cos({goc}) xấp xỉ = {cos_xap_xi}")
print(f"cos({goc}) thực tế = {cos_thuc_te}")
print(f"Sai số = {abs(cos_thuc_te - cos_xap_xi)}")