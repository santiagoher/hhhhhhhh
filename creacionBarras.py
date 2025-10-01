import barcode
from barcode.writer import ImageWriter
from PIL import Image, ImageDraw, ImageFont
import textwrap

# LISTA DE PRODUCTOS (AGREGA TODOS LOS QUE NECESITES)
productos = [
    {
        "codigo": "LMTS-KA6013",
        "titulo": "KIT ARRASTRE",
        "descripcion": "XTZ150 15T-45T - 428HPO-132 DORADA ORING"
    },
]
  
# CONFIGURACIÓN DE FUENTES - TAMAÑOS MÁS GRANDES
try:
    font_bold = ImageFont.truetype("arialbd.ttf", 24)  # ↑ Aumentado de 22 a 28
    font_normal = ImageFont.truetype("arial.ttf", 24)  # ↑ Aumentado de 18 a 24
except:
    try:
        font_bold = ImageFont.truetype("Arial Bold.ttf", 28)
        font_normal = ImageFont.truetype("arial.ttf", 24)
    except:
        # Si no encuentra fuentes, usar tamaño por defecto pero más grande
        font_bold = ImageFont.load_default()
        font_normal = ImageFont.load_default()
        print("⚠️  Usando fuentes por defecto - los tamaños pueden variar")

def generar_etiqueta(codigo, titulo, descripcion):
    """Genera una etiqueta con código de barras"""
    # Generar código de barras
    cod_barra = barcode.get('code128', codigo, writer=ImageWriter())
    filename = f"{codigo}"
    cod_barra.save(filename) 

    # Abrir la imagen del código
    img = Image.open(f"{filename}.png")
    width, height = img.size

    # Nueva imagen MÁS ALTA para acomodar texto más grande
    new_height = height + 180  # ↑ Aumentado de 140 a 180
    new_img = Image.new("RGB", (width, new_height), "white")
    new_img.paste(img, (0, 110))  # ↑ Ajustada posición del código de barras

    # Preparar dibujo
    draw = ImageDraw.Draw(new_img)

    # Dibujar TÍTULO en NEGRITA (centrado)
    text_width_bold = draw.textlength(titulo, font=font_bold)
    draw.text(((width - text_width_bold) / 2, 20), titulo, font=font_bold, fill="black")  # ↑ Ajustada posición Y

    # Dibujar DESCRIPCIÓN con texto MÁS GRANDE
    if descripcion:
        # Menos caracteres por línea porque la fuente es más grande
        lineas = textwrap.wrap(descripcion, width=30)  # ↓ Reducido de 40 a 30
        y_text = 50  # ↑ Ajustada posición inicial
        
        for linea in lineas:
            text_width = draw.textlength(linea, font=font_normal)
            draw.text(((width - text_width) / 2, y_text), linea, font=font_normal, fill="black")
            y_text += 32  # ↑ Más espacio entre líneas (era 25)

    # Guardar etiqueta
    new_img.save(f"{filename}_etiqueta.png")
    return f"{filename}_etiqueta.png"

# GENERAR TODAS LAS ETIQUETAS
print("🚀 GENERANDO ETIQUETAS CON TEXTO MÁS GRANDE...")
for producto in productos:
    archivo = generar_etiqueta(
        producto["codigo"], 
        producto["titulo"],  
        producto["descripcion"]
    )
    print(f"✅ Generado: {archivo}")

print(f"\n🎉 Total de etiquetas generadas: {len(productos)}")

