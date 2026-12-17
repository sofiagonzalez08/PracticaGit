TASA_BCV = 940.77
monto_usd = float(input("Ingresa el monto en USD (entre 1 y 100): "))
if 1<= monto_usd<=100:
    monto_bs = monto_usd * TASA_BCV
    print(monto_usd, "USD = ", "Bs. ", round(monto_bs, 2))
else:
    print("Error: El monto debe estar entre 1$ y 100$. Por favor, vuelve a intentar")