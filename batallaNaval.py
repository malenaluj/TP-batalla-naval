from typing import Any
from biblioteca import *



## Ejercicio 1

def cantidadDeBarcosDeTamaño(barcos: list[BarcoEnGrilla], tamaño: int) -> int: 
    """ 
    Esta funcion cuenta cuantos barcos de un longitud "tamaño" hay.

    Pre: BarcosValido

    Args:
        barcos (list[list[str , int]]): es una lista de BarcoEnGrilla, donde BarcoEnGrilla es una lista de posiciones.
        tamaño (int): es la longitud de los barcos que queremos contar cuantos hay.  

    Return:
         Devuelve la cantidad de barcos que hay en "barcos" de longitud "tamaño".
    """
    contar:int=0
    for posicion in barcos: 
        if len(posicion) == tamaño:
            contar += 1
             
    return contar

## Ejercicio 2

def grillaVacia (cantidadDeFilas:int, cantidadDeColumnas: int)->Grilla:
    res: list[Celda]=[]                       
    resultado:Grilla=[] 
    total_filas = cantidadDeFilas 

    while total_filas >= 1:
        total_columnas = cantidadDeColumnas 
        res=[]
        while total_columnas >= 1:
            res.append(VACÍO) 
            total_columnas -= 1
        resultado.append(res) 
        total_filas -= 1    
    return resultado

def nuevoTablero(cantidadDeFilas:int, cantidadDeColumnas: int)-> Tablero:
    res: Tablero=() 
    res = (grillaVacia(cantidadDeFilas, cantidadDeColumnas), grillaVacia(cantidadDeFilas, cantidadDeColumnas))
    return res


def nuevoJuego(cantidadDeFilas: int,cantidadDeColumnas: int,barcosDisponibles: list[Barco]) -> EstadoJuego:
     """ Esta funcion me devuelve el estado de un juego, con tableros vacios y sus dimensiones. 

    Pre:  cantidadDeFilasValida: las filas estan en un rango desde 1 hasta 26 inclusive.
          cantidadDeColumnasValida: el rango de columnas es mayor igual a 1. 
          cantidadDeBarcosValida: 'barcosDisponibles' no debe ser una lista vacia. 

    Args: cantidadDeFilas(int) : El numero de filas de cada grilla de mi tablero. 
          cantidadDeColumnas(int) : El numero de columnas de cada grilla de mi tablero. 
          barcosDisponibles(list[int]): lista de tamaños de barcos disponibles para poder colocar en mi tablero.

    Retrun: 
          Devuelve una tupla de 5 componentes: el primero es una tupla con las dimensiones de mi grilla, el segundo es una  lista de 'barcosDisponibles', el tercero es una lista con el jugador, el cuarto y el quinto son dos tableros compuestos por dos grillas vacias, de dimension igual a las de mi primer componente.  
    """
     resultado: tuple[Dimensiones,list[Barco],list[Jugador],Tablero,Tablero] = ()
     resultado=((cantidadDeFilas, cantidadDeColumnas),barcosDisponibles ,[UNO] , nuevoTablero(cantidadDeFilas, cantidadDeColumnas),nuevoTablero(cantidadDeFilas, cantidadDeColumnas))
    
     return resultado



# ## Ejercicio 4


def dispararEnPosición(estado_juego: EstadoJuego, posición: Posición) -> ResultadoDisparo: 
    """ 
    Realiza un disparo en una posicion 'posicion' especifica sobre el tablero del opnente y se actaliza 'estado_juego'.

    Pre: 
         juegoValido: esEstadoDeJuegoValido(estado_juego).
         laPosicionEsValidaEnLaGrilla: verifica que la posicion 'posicion' este dentro de la dimension de la grilla.
         posicionNoAtacada: asegura que la celda de la posicion 'posicion' sea igual a VACIO. 

    Args: 
          estado_juego(EstadoJuego): estado del juego actual. 
          posicion(tuple[str,int]): posicion donde va a caer el disparo. 

    Return: 
           ResultadoDisparo: me devuelve NADA si el disparo cayo en agua y TOCADO si cayo en una posicion contenida por un barco.

    """
    actual : Jugador = turno(estado_juego)
    oponente : Jugador 
    if actual == UNO: 
        oponente = DOS 
    else : 
        oponente = UNO

    if turno(estado_juego) == actual: 
        if celdaEnPosición(grillaLocal(tableroDeJugador(estado_juego, oponente)),posición) == VACÍO:
            cambiarCeldaGrilla(grillaLocal(tableroDeJugador(estado_juego, oponente)), posición ,AGUA)
            cambiarCeldaGrilla(grillaOponente(tableroDeJugador(estado_juego, actual)), posición ,AGUA)
            res = NADA
        if celdaEnPosición(grillaLocal(tableroDeJugador(estado_juego, oponente)),posición) == BARCO:
            cambiarCeldaGrilla(grillaLocal(tableroDeJugador(estado_juego, oponente)), posición , BARCO) 
            cambiarCeldaGrilla(grillaOponente(tableroDeJugador(estado_juego, actual)), posición , BARCO) 
            res = TOCADO
    cambiarTurno(estado_juego)

    return res 


# ## Ejercicio 5

def numeroALetra (posicion : tuple[int,int])-> Posición:
    indice_fila, indice_columna = posicion 
    letra = "A"
    fila = 0
    while fila < indice_fila:
        letra = siguienteLetra(letra)
        fila += 1
    return (letra, indice_columna + 1)

def chequearPosiciones(grilla: Grilla, posicionDeArranque: Posición , direccion : Dirección , barco : BarcoEnGrilla , visto: list[Posición]):
    posicionActual = posicionDeArranque 
    while hayPosiciónAdyacenteAl(grilla, posicionActual, direccion) and celdaEnPosición(grilla, posiciónAdyacenteAl(grilla, posicionActual, direccion)) == BARCO:
                         posicionActual = posiciónAdyacenteAl(grilla, posicionActual, direccion)
                         barco.append(posicionActual)
                         visto.append(posicionActual)

# agregue esta funcion "chequearPosiciones" para corregir la modularizacion. 
#Asi en vez de hacer dos while puedo llamar a esta funcion cambiando la direccion hacia arriba o derecha 

def barcosEnGrilla(grilla: Grilla) -> list[BarcoEnGrilla]:  
     """ 
     Busca y devuelve los barcos que hay en la grilla 'grilla'.  

     Pre:  laGrillaEsValida:esGrillaValida(grilla)
           hayUnaUnicaFormaDeConstruirBarcos: noHayMasDeUnaFormaDeConstruirUnBarcoDesde(grilla, posicion)

     Args: grilla(list[list[Celda]]): es una grilla compuesta por celdas que pueden ser VACIO, BARCO o AGUA.

     Return: list[BarcoEnGrilla]: es una lista con los barcos pertenecientes de la grilla 'grilla'.
     """
     posicion_barco: Posición = () 
     resultado:list[BarcoEnGrilla]=[] 
     visto:list[Posición]=[]
     for fila in range(len(grilla)): 
         for columna in range(len(grilla[fila])):
             res:BarcoEnGrilla=[]
             if not numeroALetra((fila,columna)) in visto:  
                 if grilla[fila][columna] == BARCO:
                     posicion_barco= (fila,columna)
                     posicion_valida_barco = numeroALetra (posicion_barco) # agregue esta variable para no repetir la llamada de la funcion numeroAletra tantas veces
                     res.append(posicion_valida_barco)
                     visto.append(posicion_valida_barco)
                    
                     
                     # con este se mueve a la derecha 
                     chequearPosiciones (grilla , posicion_valida_barco, DERECHA, res , visto)
                     # y con esta se mueve hacia arriba 
                     chequearPosiciones (grilla, posicion_valida_barco, ARRIBA , res , visto)

                     resultado.append(res)
             
                   
     return resultado 

## EJERCICIO 3 #* Bien


def coincidenPosicionesAtacadas(tablero:Tablero , tableroOponente:Tablero) -> bool: 
    
    # donde J1 =  jugador 1 y J2 es jugador 2 
    grillaLocalJ1:Grilla = tablero[0]
    grillaOponenteJ1: Grilla = tablero[1]
    grillaOponenteJ2: Grilla = tableroOponente[1] 
    grillaLocalJ2: Grilla = tableroOponente[0]
    
    for i in range(len(grillaOponenteJ1)): 
        for j in range(len(grillaOponenteJ1[i])): 
            if grillaOponenteJ1[i][j] != VACÍO and grillaOponenteJ1[i][j] != grillaLocalJ2[i][j]:
                return False 
    for f in range(len(grillaOponenteJ2)):
        for c in range(len(grillaOponenteJ2[f])): 
            if grillaOponenteJ2[f][c] != VACÍO and grillaOponenteJ2[f][c] != grillaLocalJ1[f][c]:
             return False  
    return True


    
def mismosElementos (lista1:list[Any], lista2:list[Any])-> bool:
        res:bool = True
        for i in range(len(lista1)):
            if cantidadDeApariciones(lista1[i], lista1) != cantidadDeApariciones(lista1[i], lista2): 
                res= False 
        
        for i in range(len(lista2)):
            if cantidadDeApariciones(lista2[i], lista2) != cantidadDeApariciones(lista2[i], lista1):
                res = False
        return res 


def tamaños(barcos: list[BarcoEnGrilla]) -> list[Barco]: 
     res:list[Barco]=[] 

     for barco in barcos: 
         res.append(len(barco))

     return res 


def coincidenBarcosEnGrilla(barcos:list[Barco] , grilla: Grilla) -> bool: 
    return mismosElementos(barcos,tamaños(barcosEnGrilla(grilla))) 


def tableroValidoEnJuego(tablero:Tablero, estadoDeJuego: EstadoJuego) -> bool: 
    return grillaVálidaEnJuego(grillaLocal(tablero),estadoDeJuego) and grillaVálidaEnJuego(grillaOponente(tablero),estadoDeJuego) and coincidenBarcosEnGrilla(barcosDisponibles(estadoDeJuego),grillaLocal(tablero))



def esEstadoDeJuegoVálido(estadoDeJuego: EstadoJuego) -> bool:
     """ 
     Verifica que 'estadoDejuego' cumpla con todas las condiciones para que sea un juego valido. 

     Pre: True 

     Args: estadoDejuego(EstadoJuego): estado del juego actual. 

     Return: bool: es True si cumple todas las condiciones de ser un juego valido, sino devuelve False. 
     """
     res:bool = True 

     if  cantidadDeFilasEstadoJuego(estadoDeJuego) < 1 or cantidadDeFilasEstadoJuego(estadoDeJuego) > 26 :
         res= False 
     elif cantidadDeColumnasEstadoJuego(estadoDeJuego) < 0: 
         res = False 
     elif len(estadoDeJuego[2]) != 1: 
         res = False 
     elif len(barcosDisponibles(estadoDeJuego)) <= 0: 
         res = False 
     elif tableroValidoEnJuego(tableroDeJugador(estadoDeJuego, UNO),estadoDeJuego) == False or tableroValidoEnJuego(tableroDeJugador(estadoDeJuego, DOS),estadoDeJuego) == False:
         res= False 
     elif coincidenPosicionesAtacadas(tableroDeJugador(estadoDeJuego,UNO), tableroDeJugador(estadoDeJuego,DOS)) == False:
         res = False   
     return res 




##EJERCICIO 6 
def esAgua(posicion: Posición , grilla: Grilla) -> bool: 
    res:bool = True 
    if celdaEnPosición(grilla,posicion) != AGUA:
        res= False 
    return res 

def cantidadDePosicionesConAgua(grilla:Grilla) -> int: 
    res:int=0

    for fila in range(len(grilla)):
        for columna in range(len(grilla[0])): 
            if esAgua(numeroALetra((fila,columna)),grilla) == True: 
                res += 1 

    return res 


def barcoDescubiertoEn(barco:BarcoEnGrilla, grilla: Grilla)-> bool: 
    res:bool=False
    for posicion in barco: 
        if celdaEnPosición(grilla,posicion) != VACÍO:
            return True 
    return res 

    
def cantidadDeBarcosDescubiertos(estadoDeJuego: EstadoJuego , jugador: Jugador) -> int: 
    contador:int=0
    if jugador == UNO:
        
        listaBarcosJ1:list[BarcoEnGrilla]= barcosEnGrilla(grillaLocal(tableroDeJugador(estadoDeJuego, DOS)))

        for barco in listaBarcosJ1:
            if barcoDescubiertoEn(barco,grillaOponente(tableroDeJugador(estadoDeJuego,UNO)))== True:
                contador += 1 
    
    if jugador == DOS: 
        
        listaBarcosJ2:list[BarcoEnGrilla]= barcosEnGrilla(grillaLocal(tableroDeJugador(estadoDeJuego, UNO)))

        for barco in listaBarcosJ2:
            if barcoDescubiertoEn(barco,grillaOponente(tableroDeJugador(estadoDeJuego,DOS)))== True:
                contador += 1 
    
    return contador

def punteriaDeJugador(estadoDeJuego:EstadoJuego, jugador:Jugador) -> int: 
    
    return (cantidadDeBarcosDescubiertos(estadoDeJuego,jugador)) - (cantidadDePosicionesConAgua(grillaOponente(tableroDeJugador(estadoDeJuego,jugador))))

def elJugadorConMejorPuntería(estadoDeJuego: EstadoJuego) -> Jugador: 
    """
    Compara que jugador tiene la mejor punteria.

    Pre: juegoValido : esEstadoDeJuegoValido(estadoDeJuego)
         losJugadoresNoTienenLaMismaPunteria : punteriaDeJugador(estadoDeJuego,UNO) != punteriaDeJugador(estadoDeJuego,DOS)

    Args: estadoDeJuego: estado del juego actual. 

    Return: devuelve el jugador (UNO o DOS) que haya tenido la mejor punteria. 
    """
    if punteriaDeJugador(estadoDeJuego , UNO) > punteriaDeJugador(estadoDeJuego, DOS): 
        return UNO
    
    else: 
        return DOS
