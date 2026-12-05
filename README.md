# programa-python-fase_5-problema_2
Fase 5 - Fundamentos de Programación UNAD. Promoción en el menú de un restaurante con Python.

El programa está diseñado principalmente para ofrecer a un restaurante la posibilidad de contar con un sistema automatizado de promociones y descuentos en los productos de su menú.
Aunque actualmente se trata de una prueba que utiliza una matriz creada manualmente, la idea a futuro es optimizar el programa e incorporar una fuente de datos automática que le permita al área administrativa mantener la información actualizada.
Esto podría realizarse mediante la lectura de archivos Excel o, posteriormente, mediante la conexión a una base de datos utilizando la librería PYODBC.

## Estructura del código
La estructura del código se desarrolla de la siguiente manera:

Se crea una matriz con los platos correspondientes a la carta del restaurante.
Se definen las condiciones para determinar qué platos pueden acceder al descuento establecido.
Se crea la primera función, encargada de calcular el valor final de los platos después de aplicar el descuento correspondiente.
Para brindar una mejor presentación visual, se agrega el símbolo "$" y se convierte el valor numérico en un formato monetario, eliminando los decimales.
Finalmente, se organiza la información de la matriz y se presenta una tabla que muestra el menú, su categoría, el valor original y el valor con descuento.

## Tipos de datos utilizados:
String: Se utiliza para almacenar los nombres de los platos, las categorías y los textos que se muestran en el informe.
Int: Se utiliza para almacenar los precios originales de los platos y el umbral de precio establecido.
Float: Se utiliza para representar el porcentaje de descuento y realizar los cálculos correspondientes.
Boolean: Se utiliza en las condiciones lógicas para determinar si un plato cumple con los requisitos para recibir el descuento.

## Funciones utilizadas
calculo_precio(): Comprueba si el plato pertenece a la categoría establecida y si supera el umbral de precio. Si cumple ambas condiciones, aplica el descuento del 15%.
valor_monetario(): Convierte los valores numéricos en una representación visual de formato monetario, agregando el símbolo "$" y utilizando puntos como separadores de miles.
mostrar_informe(): Recorre la matriz del menú, calcula los descuentos correspondientes y muestra una tabla con los resultados finales. También cuenta cuántos platos recibieron descuentos.

## Cómo ejecutarlo
Menu_Restaurante.py

## Autor
Kevin Puentes Murillo - Fundamentos de Programación (213022) - UNAD
