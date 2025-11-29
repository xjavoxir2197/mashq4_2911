# 1. İki ədədin cəmini tapmaq
cəm = lambda a, b: a + b

# 2. Ədədin kvadratını tapmaq
kvadrat = lambda x: x ** 2

# 3. Ədədi tərsinə çevirmək
tərs = lambda x: str(x)[::-1]

# 4. Verilən siyahıdan yalnız müsbət ədədləri seçmək
siyahi = [1, -3, 4, -2, 5, -6]
müsbət_ədədlər = filter(lambda x: x > 0, siyahi)

# 5. Verilən siyahıdakı ədədləri cüt və tək olaraq ayırmaq
cüt = filter(lambda x: x % 2 == 0, siyahi)
tək = filter(lambda x: x % 2 != 0, siyahi)

# Nəticələri çap edək:
print(f"3 və 5-in cəmi: {cəm(3, 5)}")  # Nəticə: 8
print(f"4-ün kvadratı: {kvadrat(4)}")  # Nəticə: 16
print(f"12345-in tərsi: {tərs(12345)}")  # Nəticə: '54321'
print(f"Müsbət ədədlər: {list(müsbət_ədədlər)}")  # Nəticə: [1, 4, 5]
print(f"Cüt ədədlər: {list(cüt)}")  # Nəticə: [2, 4, 6]
print(f"Tək ədədlər: {list(tək)}")  # Nəticə: [1, 3, 5]
