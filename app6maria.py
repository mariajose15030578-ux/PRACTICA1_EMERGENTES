#sentencias
temperatura=int(input("Indica la temeperatura: "))

if temperatura > 28:
    print("esta haciendo color")
else:
    print("hace frio")

if temperatura > 28:
    print("esta haciendo color")
elif temperatura > 20:
    print("es un dia agradable")
elif temperatura > 10:
    print("hace un poco de frio")
else:
     print("hace frio brrr")

print("proceso concluido")