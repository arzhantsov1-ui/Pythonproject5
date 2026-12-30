msc_price = 13_000
spb_price = 10_000
ekp_price = 8_000

dist = input ("Введите пункт назначения( msc, spb, ekp ): ")
adults = int(input ("Введите количество взрослых: " ))
kids = int(input("Введите количество детей: "))

# if dist == "msc":
# #     price = msc_price * (2 * adults + kids) // 2
# # elif dist == "spb":
# #     price = spb_price * (2 * adults + kids) // 2
# # else :
# #     price = ekp_price * (2 * adults + kids) // 2

if dist == "msc":
    dist_price = msc_price
elif dist == "spb":
    dist_price = spb_price
else:
    dist_price = ekp_price

total = dist_price * (2 * adults + kids) // 2

print("Цена поездки : ", total )