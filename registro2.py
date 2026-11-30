from supabase import create_client, Client

#1. credenciales de conexión (sustituir con las de tu proyecto)
URL = "PEGA_AQUI_TU_PROJECT_URL"
KEY = "PEGA_AQUI_TU_ANON_PUBLIC_KEY"

supabase: Client = create_client(URL, KEY)

print("===SISTEMA DE REGISTRO DE USUARIOS===")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("Ingresa tu contraseña (mínimo de 6 caracteres): ")

#2. Registro y envio atomático de correo de verificación
try:
    respuesta = supabase.auth.sign_up({
      "email": correo,
      "password": contrasena
    })
  print ("\n ¡Registro exitoso!")
  print ("Se ha enviado un correo de verificación a: ", correo)
  print ("Revisa tu bandeja de entrada o bandeja de spam.")
except Exception as error:
  print("\nOcurrión un error:", error)
