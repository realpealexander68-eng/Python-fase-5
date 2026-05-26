# Datos iniciales [id, duracion(s), clicks]
datos = [
    [1, 200, 500], 
    [2, 134, 180], 
    [3, 400, 800], 
    [4, 350, 600], 
    [5, 130, 220]
]

#funcion prara clasificar resultados
def clasificar_compromiso(duracion,clicks):
    if duracion > 180 and clicks > 8:
        return 'alto'
    elif duracion < 60 or clicks < 3:
        return 'bajo'
    else:
        return "medio"

#recorrer la lista y mostrar resultado
print("evaluacion de compromiso")
for fila in datos:
    id_cliente=fila[0]
    tiempo=fila[1]
    cantidad_click=fila[2]
    nivel=clasificar_compromiso(tiempo,cantidad_click)
    print(f"cliente {id_cliente}: {nivel} compromiso")
    

