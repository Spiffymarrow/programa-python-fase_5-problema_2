#Kevin Stiwen Puentes Murillo
#Programa: INGENIERIA EN INTELIGENCIA ARTIFICIAL Y CIENCIA DE DATOS
#Código Fuente: Autoría propia

#matriz del menu
menu = [["Pasta", "Plato Fuerte", 28000],
        ["Risotto", "Plato Fuerte", 32000],
        ["Frijolada", "Plato Fuerte", 25000],
        ["Costillas de Cerdo", "Plato Fuerte", 35000],
        ["Empanadas", "Entrada", 15000],
        ["Arepas", "Entrada", 10000],
        ["Limonada Cerezada", "Bebida", 10000],
        ["Coca-cola", "Bebida", 7000],
        ["Tiramisu", "Postre", 15000],
        ["Helado", "Postre", 12000]
        ]
#definicion de que tipos de platos entran en el descuento
categoria_objetivo = "Plato Fuerte"
umbral_precio = 30000
porcentaje_descuento = 0.15

#funciones correspondientes al calculo del descuento
def calculo_precio (categoria, precio_base): 
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        resultado = precio_base - (precio_base * porcentaje_descuento)
    else:
        resultado = precio_base
    return resultado

def valor_monetario (valor):
    return "$" + format(round(valor), ",").replace(",",".")

def mostrar_informe(matriz):
    print ("Descuentos de Temporada")
    print (f"{'Menu':<20}{'Categoria':<20}{'Valor Plato':<24}{'Valor con Descuento':<28}")
    contador = 0
    for fila in matriz:
        plato = fila[0]
        categoria = fila[1]
        precio = fila[2]
        precio_final = calculo_precio(categoria, precio)
        print (f"{plato:<20}{categoria:20}{valor_monetario(precio):<24}{valor_monetario(precio_final):<28}")
        if precio_final < precio:
            contador += 1

    print ("Platos con descuento", contador)

mostrar_informe(menu)
