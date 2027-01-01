while True:
    try:
        soni = int(input("Nechta baho kiritmoqchisiz? "))
        if soni > 0:
            break
        print("Baho soni 0 dan katta bo'lishi kerak.")
    except ValueError:
        print("Iltimos, butun son kiriting.")

jami_ballar = []
for i in range(soni):
    while True:
        try:
            baho = int(input(f"{i + 1}-bahoni kiriting: "))
            if 0 <= baho <= 100:
                jami_ballar.append(baho)
                break
            print("Baho 0 dan 100 gacha bo'lishi kerak.")
        except ValueError:
            print("Iltimos, butun son kiriting.")

otganlar = sum(baho >= 60 for baho in jami_ballar)
yiqilganlar = soni - otganlar

print(f"Jami baholar soni: {soni}")
print(f"O'rtacha baho: {sum(jami_ballar) / soni}")
print(f"Eng yuqori baho: {max(jami_ballar)}")
print(f"Eng past baho: {min(jami_ballar)}")
print(f"O'tganlar soni: {otganlar}")
print(f"Yiqilganlar soni: {yiqilganlar}")
