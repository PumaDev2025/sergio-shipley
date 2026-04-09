"""
Generador de QR con información de contacto (formato vCard 3.0)
Al escanear el QR, el teléfono muestra: nombre, cargo, empresa,
teléfono móvil, correo electrónico y dirección.
"""

import qrcode
from PIL import Image

# ─────────────────────────────────────────
#  DATOS DE CONTACTO  (edita aquí)
# ─────────────────────────────────────────
NOMBRE       = "Sergio Shipley Pastén"
CARGO        = "Business Developer"
EMPRESA      = "Puga, Mujica Asociados S.A."
TELEFONO     = "+56966572733"
CORREO       = "sshipley@pugamujica.cl"
DIRECCION    = "Badajoz 45 Piso 5, Edificio Los Fundadores 2, Las Condes, Santiago, Chile"
WEB          = "https://www.pugamujica.cl/"
ARCHIVO_QR   = r"C:\Users\Public\qr_contacto\qr_sergio_shipley.png"
# ─────────────────────────────────────────

# Construir MeCard (formato compacto, QR mucho más simple)
# Apellido,Nombre  →  el teléfono muestra el nombre completo correctamente
apellido   = NOMBRE.split()[-1]
nombres    = " ".join(NOMBRE.split()[:-1])
# Dirección omitida: ya está impresa en la tarjeta → QR más simple y escaneable
# URL sin https://www. para ahorrar caracteres
url_corta  = WEB.replace("https://www.", "").rstrip("/")
vcard = (
    f"MECARD:N:{apellido},{nombres};"
    f"ORG:{EMPRESA};"
    f"NOTE:{CARGO};"
    f"TEL:{TELEFONO};"
    f"EMAIL:{CORREO};"
    f"URL:{url_corta};;"
)

print("── Contenido vCard ──────────────────────────")
print(vcard)
print("─────────────────────────────────────────────\n")

# Generar el QR
qr = qrcode.QRCode(
    version=None,           # ajuste automático del tamaño
    error_correction=qrcode.constants.ERROR_CORRECT_L,  # 7% corrección → QR más simple
    box_size=12,
    border=4,
)
qr.add_data(vcard)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save(ARCHIVO_QR)

print(f"✅ QR generado: {ARCHIVO_QR}")
print(f"   Tamaño imagen: {img.size[0]}x{img.size[1]} px")
print("\nEscanea el QR con la cámara del teléfono para añadir el contacto.")
