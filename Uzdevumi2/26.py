"""
Spēles 'Duelis' galvenais modulis.
Autors: Kristiāns Burševics (2026)
"""

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 2) * veiksme


print (f"{vards} duelī iegūst {rezultats:.1f} punktus!")