import math

def giai_phuong_trinh(*he_so):
    n = len(he_so)
    
    if n == 2:
        a, b = he_so
        if a == 0:
            if b == 0:
                return "Vô số nghiệm"
            else:
                return "Vô nghiệm"
        else:
            return f"x = {-b/a:.2f}"
        
    elif n == 3:
        a, b, c = he_so
        if a == 0:
            return giai_phuong_trinh(b, c)
        delta = b**2 - 4*a*c
        if delta < 0:
            return "Vô nghiệm"
        elif delta == 0:
            return f"x = {-b/(2*a):.2f}"
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            return f"x1 = {x1:.2f}, x2 = {x2:.2f}"
    
    return "Số hệ số không hợp lệ"

print("Nhập các hệ số cách nhau bằng khoảng trắng (2 số cho bậc 1, 3 số cho bậc 2):")
he_so = list(map(float, input().split()))
print("Kết quả:", giai_phuong_trinh(*he_so))