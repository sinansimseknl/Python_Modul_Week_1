yas = int(input("Enter your age: "))

if yas < 18:
    print("You are not an adult")
else:
    print("You are an adult")

dogum_yili = int(input("Enter your birth year: "))
hesaplanan_yas = 2025 - dogum_yili

print("Calculated age (based on 2025):", hesaplanan_yas)