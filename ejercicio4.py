clave = ""
while clave.strip() != "12345":
    clave = input("Ingresa la contraseña: ").strip()
if clave == "12345":
    print("Acceso permitido.")
else:
    print("Contraseña insegura, ingres otra. ")