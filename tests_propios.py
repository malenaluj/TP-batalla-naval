import unittest
from batallaNaval import *

# # Tests
# Tests Ejercicio 1
class cantidadDeBarcosDeTamaño_Test(unittest.TestCase):
    def test_longitud_2_hay_uno_en_el_medio(self): # Un ejemplo de test 
        barcos = [[('H',3), ('H',4), ('H',5)],
                  [('F',4), ('E',4)],
                  [('B',4), ('B',3), ('B',2)]]       
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,2),1)
        self.assertEqual(barcos, [[('H',3), ('H',4), ('H',5)],
                                  [('F',4), ('E',4)],
                                  [('B',4), ('B',3), ('B',2)]] )
    
    def test_barco_simple_de_uno(self): #un solo barco simple   
        barcos= [[('D',3)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,1),1)
        self.assertEqual(barcos,[[('D',3)]])
    
    def test_un_barco_mas_extenso_horizontal(self): #un solo barco mas extenso en horizontal   
        barcos= [[('A',5),('A',6),('A',7),('A',8)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,4),1)
        self.assertEqual(barcos,[[('A',5),('A',6),('A',7),('A',8)]])
    
    def test_un_barco_mas_extenso_en_vertical(self): #un solo barco mas extenso en vertical
        barcos= [[('D',3),('E',3),('F',3),('G',3)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,4),1)
        self.assertEqual(barcos,[[('D',3),('E',3),('F',3),('G',3)]])
    
    def test_dos_barcos_en_cualquier_direccion(self): #solo dos barcos tanto en horizontal como vertical
        barcos= [[('D',3),('E',3),('F',3)],[('G',6),('H',7),('I',8)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,3),2)
        self.assertEqual(barcos,[[('D',3),('E',3),('F',3)],[('G',6),('H',7),('I',8)]])
    
    def test_muchos_barcos_distintas_posiciones(self): #muchos barcos en distintas posiciones, vemos 2 barcos de longuitud 4
        barcos= [[('H',10),('I',10),('J',10),('K',10)],[('G',3),('H',3),('I',3)],[('D',8),('D',9)],[('A',1),('B',1)],[('E',5),('E',6),('E',7),('E',8)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,4),2)
        self.assertEqual(barcos,[[('H',10),('I',10),('J',10),('K',10)],[('G',3),('H',3),('I',3)],[('D',8),('D',9)],[('A',1),('B',1)],[('E',5),('E',6),('E',7),('E',8)]])
        
# Tests Ejercicio 2
class nuevoJuego_Test(unittest.TestCase):
     def test_2x2_y_un_barco_longitud_2(self): # grilla 2x2 barco de longuitud 2
         grillaUNO_local = [[VACÍO, VACÍO],
                            [VACÍO, VACÍO]]
        
         grillaUNO_oponente = [[VACÍO, VACÍO],
                               [VACÍO, VACÍO]]
        
         grillaDOS_local = [[VACÍO, VACÍO],
                            [VACÍO, VACÍO]]
        
         grillaDOS_oponente = [[VACÍO, VACÍO],
                               [VACÍO, VACÍO]]
        
         juego = nuevoJuego(2,2,[2])
        
         self.assertEqual(juego[0], (2,2))
         self.assertTrue(juego[1], [2])
         self.assertEqual(juego[2], [UNO])
         self.assertEqual(juego[3], (grillaUNO_local, grillaUNO_oponente))
         self.assertEqual(juego[4], (grillaDOS_local, grillaDOS_oponente))

     def test_1x1_un_barco_longitud_1(self): # grilla 1x1 con barco longuitud 1
        grillaUNO_local = [[VACÍO]]
        grillaUNO_oponente = [[VACÍO]]
        grillaDOS_local = [[VACÍO]]
        grillaDOS_oponente = [[VACÍO]]

        juego = nuevoJuego(1, 1, [1])

        self.assertEqual(juego[0], (1, 1))
        self.assertEqual(juego[1], [1])
        self.assertEqual(juego[2], [UNO])
        self.assertEqual(juego[3], (grillaUNO_local, grillaUNO_oponente))
        self.assertEqual(juego[4], (grillaDOS_local, grillaDOS_oponente))

     def test_grilla_3x1_barco_2(self): #grilla 3x1 con barco longuitud 1
        grillaUNO_local = [
        [VACÍO],
        [VACÍO],
        [VACÍO]
    ]
        grillaUNO_oponente = [
        [VACÍO],
        [VACÍO],
        [VACÍO]
    ]
        grillaDOS_local = [
        [VACÍO],
        [VACÍO],
        [VACÍO]
    ]
        grillaDOS_oponente = [
        [VACÍO],
        [VACÍO],
        [VACÍO]
    ]
        juego = nuevoJuego(3, 1, [2])
        self.assertEqual(juego[0], (3, 1))
        self.assertEqual(juego[1], [2])
        self.assertEqual(juego[2], [UNO])
        self.assertEqual(juego[3], (grillaUNO_local, grillaUNO_oponente))
        self.assertEqual(juego[4], (grillaDOS_local, grillaDOS_oponente))

     def test_distinto_1x3_barco_3(self): #grilla 1x3 con barco longuitud 3
         grillaUNO_local = [[VACÍO, VACÍO, VACÍO]]
        
         grillaUNO_oponente = [[VACÍO, VACÍO, VACÍO]]
        
         grillaDOS_local = [[VACÍO, VACÍO, VACÍO]]
        
         grillaDOS_oponente = [[VACÍO, VACÍO ,VACÍO]]
        
         juego = nuevoJuego(1,3,[3])
        
         self.assertEqual(juego[0], (1,3))
         self.assertTrue(juego[1], [3])
         self.assertEqual(juego[2], [UNO])
         self.assertEqual(juego[3], (grillaUNO_local, grillaUNO_oponente))
         self.assertEqual(juego[4], (grillaDOS_local, grillaDOS_oponente))

     def test_3x3_dos_barcos_longitudes_2_y_3(self): #grilla 3x3 con barcos longuitud 2 y 3
        
        grillaUNO_local = [[VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO]]

        grillaUNO_oponente = [[VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO]]

        grillaDOS_local = [[VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO]]

        grillaDOS_oponente = [[VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO]]

        juego = nuevoJuego(3, 3, [2, 3])
        
        self.assertEqual(juego[0], (3, 3))
        self.assertEqual(juego[1], [2, 3])
        self.assertEqual(juego[2], [UNO])
        self.assertEqual(juego[3][0], grillaUNO_local)
        self.assertEqual(juego[3][1], grillaUNO_oponente)
        self.assertEqual(juego[4][0], grillaDOS_local)
        self.assertEqual(juego[4][1], grillaDOS_oponente)
        
     def test_4x4_dos_barcos_longitudes_1_y_3(self): # grilla 4x4 con barcos longuitud 1 y 3
        grillaUNO_local = [[VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaUNO_oponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDOS_local = [[VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO],
                           [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDOS_oponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO],
                              [VACÍO, VACÍO, VACÍO, VACÍO]]

        juego = nuevoJuego(4, 4, [1, 3])

        self.assertEqual(juego[0], (4, 4))
        self.assertEqual(juego[1], [1, 3])
        self.assertEqual(juego[2], [UNO])
        self.assertEqual(juego[3], (grillaUNO_local, grillaUNO_oponente))
        self.assertEqual(juego[4], (grillaDOS_local, grillaDOS_oponente))


# Tests Ejercicio 3
class esEstadoDeJuegoVálido_Test(unittest.TestCase):
    def test_grilla_DOS_local_no_coincide_con_disponibles(self): # la grillaDOSlocal tiene un solo barco de tamaño 3, en lugar de dos de tamaño 2.
        grillaUnoLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, BARCO, VACÍO],
                          [VACÍO, VACÍO, BARCO, VACÍO]]
        
        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, BARCO, BARCO, BARCO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        estado = ((4,4), [2,2], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        
        self.assertFalse(esEstadoDeJuegoVálido(estado))        
        self.assertEqual(estado, ((4,4), [2,2], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))

    def test_parecido_a_ej_ambos_coinciden_es_TRUE(self): #test parecido al dado en el enucniado pero con TRUE y barcos de 2 y 3
            grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, BARCO, BARCO, BARCO], 
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
            grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
            grillaDosLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO], 
                          [VACÍO, BARCO, BARCO, BARCO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
            grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
                
            estado = ((4,4), [2,3], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        
            self.assertTrue(esEstadoDeJuegoVálido(estado))        
            self.assertEqual(estado, ((4,4), [2,3], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))
        
    def test_estado_valido_muchos_barcos_de_3_TRUE(self):
        grillaUnoLocal = [[BARCO, BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, BARCO, BARCO, BARCO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, BARCO, BARCO, BARCO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],   
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],     
                      [VACÍO, VACÍO, BARCO, BARCO, BARCO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, BARCO, BARCO, BARCO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        estado = ((5,5), [3,3,3], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((5,5), [3,3,3], [UNO],
              (grillaUnoLocal, grillaUnoOponente),(grillaDosLocal, grillaDosOponente)))


    def test_INVALIDO_incluyo_no_coincidentes_FALSE(self): #test invalido, no coinciden y agrego un agua
        grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaUnoOponente = [[AGUA, VACÍO, VACÍO, VACÍO, VACÍO],   
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, VACÍO, VACÍO, VACÍO],     
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        estado = ((5,5), [2], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((5,5), [2], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente)))
    
    def test_dimensiones_incorrectas_en_estado_FALSE(self): # El estado indica (5,5), pero las grillas reales son de 4x4
            grillaUnoLocal = [[[VACÍO, VACÍO, VACÍO, BARCO],
                             [VACÍO, VACÍO, VACÍO, BARCO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, BARCO, BARCO, VACÍO]]]

            grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]

            grillaDosLocal = [[VACÍO, VACÍO, VACÍO, BARCO],
                             [VACÍO, VACÍO, VACÍO, BARCO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, BARCO, BARCO, VACÍO]]

            grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]

            estado = ((5,5), [2,2], [UNO],
                  (grillaUnoLocal, grillaUnoOponente),
                  (grillaDosLocal, grillaDosOponente))

            self.assertFalse(esEstadoDeJuegoVálido(estado))
            self.assertEqual(estado, ((5,5), [2,2], [UNO],
                  (grillaUnoLocal, grillaUnoOponente),
                  (grillaDosLocal, grillaDosOponente)))

    def test_grilla_local_contiene_AGUA_es_INVALIDO_FALSE(self): # AGUA en la grilla LOCAL
        grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, AGUA, VACÍO, VACÍO, VACÍO],   
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]

        estado = ((5,5), [2], [UNO],
                  (grillaUnoLocal, grillaUnoOponente),
                  (grillaDosLocal, grillaDosOponente))

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((5,5), [2], [UNO],
                  (grillaUnoLocal, grillaUnoOponente),
                  (grillaDosLocal, grillaDosOponente)))
    def test_turno_invalido_mas_de_un_jugador_FALSE(self): #Turno invalido, DOS jugadores en vez de 1
        grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO]]

    
        estado = ((4,4), [2,2], [UNO, DOS],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [2,2], [UNO, DOS],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente)))
        
    def test_lista_de_barcos_vacia_FALSE(self): #un ejemplo en el que las Grillas son validas, turno valido, pero la lista de barcos esta vacia
        grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO],
                      [VACÍO, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, VACÍO, VACÍO, VACÍO]]

        estado = ((4,4), [], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente)))
        
    def test_coincidenPosAtacadas_oponente_no_coincide_FALSE_grilla_5x5(self): #no coincide con el oponente agrego un agua
    
     grillaUnoLocal = [
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],       
        [VACÍO, BARCO, BARCO, VACÍO, VACÍO],   
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
    ]
    
     grillaUnoOponente = [
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
    ]

     grillaDosLocal = [
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], 
        [VACÍO, BARCO, BARCO, VACÍO, VACÍO],     
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
    ]
    
     grillaDosOponente = [
        [AGUA, VACÍO, VACÍO, VACÍO, VACÍO],  
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
    ]

     estado = (
        (5,5),            
        [2,],             
        [UNO],            
        (grillaUnoLocal, grillaUnoOponente),
        (grillaDosLocal, grillaDosOponente)
    )

    
     self.assertFalse(esEstadoDeJuegoVálido(estado))
     self.assertEqual(
        estado,
        ((5,5), [2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
    )


   
     
    
    


# Tests Ejercicio 4
class DispararEnPosición_Test(unittest.TestCase):
    def test_disparo_en_posicion_vacia(self): #ejemplo base otorgado por el mismo test
        estado = ((5,5), [3, 2], [UNO],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )
        
        estado_esperado = ((5,5), [3, 2], [DOS],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[AGUA, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[AGUA, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )
        resultado = dispararEnPosición(estado, ("A", 1))
        self.assertEqual(resultado, NADA)
        self.assertEqual(estado, estado_esperado)


    def test_ejemplo_2_2_dado_enunciado(self): #ejemplo del enunciado del ejercicio, donde efetivamente debe dar NADA
        estado =   ((2, 2), [2], [UNO],
                  ([[BARCO, VACÍO], [BARCO, VACÍO]], 
                   [[VACÍO, VACÍO], [VACÍO, VACÍO]]),

                   ([[BARCO, BARCO],[VACÍO, VACÍO]],
                   [[VACÍO, VACÍO], [VACÍO, VACÍO]]))
        
        estado_esperado =  ((2, 2), [2], [DOS],
    ([ [BARCO, VACÍO], [BARCO, VACÍO]],
    [ [VACÍO, VACÍO], [AGUA,  VACÍO]]),

    ([[BARCO, BARCO], [AGUA,  VACÍO] ],
    [[VACÍO, VACÍO],[VACÍO, VACÍO]]))
        resultado = dispararEnPosición(estado, ("B", 1))
        self.assertEqual(resultado, NADA)
        self.assertEqual(estado, estado_esperado)


    def test_ejemplo_encuniado_pero_TOCADO(self): #utilizo el mismo ejemplo del enunciado pero ahora pongo un ejemplo en el que es TOCADO
        estado =   ((2, 2), [2], [UNO],
                  ([[BARCO, VACÍO], [BARCO, VACÍO]], 
                   [[VACÍO, VACÍO], [VACÍO, VACÍO]]),

                   ([[BARCO, BARCO],[VACÍO, VACÍO]],
                   [[VACÍO, VACÍO], [VACÍO, VACÍO]]))
        
        estado_esperado =  ((2, 2), [2], [DOS],
                        ([ [BARCO, VACÍO], [BARCO, VACÍO]],
                        [ [BARCO, VACÍO], [VACÍO,  VACÍO]]),

                        ([[BARCO, BARCO], [VACÍO,  VACÍO]],
                        [[VACÍO, VACÍO],[VACÍO, VACÍO]]))
        
        resultado = dispararEnPosición(estado, ("A", 1))
        self.assertEqual(resultado, TOCADO)
        self.assertEqual(estado, estado_esperado)


    def test_disparo_a_barco_grilla_2x3_TOACDO(self): #nuevo test pero con grilla de 2x3 donde hay un TOCADO 
        
        estado = ((2, 3), [2, 3], [UNO],
                  ([[VACÍO, VACÍO, VACÍO],
                    [VACÍO, BARCO, VACÍO]],
                   [[VACÍO, VACÍO, VACÍO],
                    [VACÍO, VACÍO, VACÍO]]),

                  ([[VACÍO, VACÍO, BARCO],
                    [BARCO, VACÍO, VACÍO]],
                   [[VACÍO, VACÍO, VACÍO],
                    [VACÍO, VACÍO, VACÍO]]))

        
        estado_esperado = ((2, 3), [2, 3], [DOS],  
                           ([[VACÍO, VACÍO, VACÍO],
                             [VACÍO, BARCO, VACÍO]],
                            [[VACÍO, VACÍO, BARCO],
                             [VACÍO, VACÍO, VACÍO]]),

                           ([[VACÍO, VACÍO, BARCO],
                             [BARCO, VACÍO, VACÍO]],
                            [[VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO]]))  

        
        resultado = dispararEnPosición(estado, ("A", 3))
        self.assertEqual(resultado, TOCADO)
        self.assertEqual(estado, estado_esperado)

    def test_disparo_nada_grilla_3x3(self): #Grilla de 3x3 disparo a NADA
    
        estado = (
        (3, 3),         
        [2, 2],          
        [UNO],           
        (
            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, BARCO, VACÍO],
             [VACÍO, VACÍO, VACÍO]],

            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]]
        ),
        (
            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]],

            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]]
        )
    )


        estado_esperado = (
        (3, 3),
        [2, 2],     
        [DOS],      
        (
            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, BARCO, VACÍO],
             [VACÍO, VACÍO, VACÍO]],

            [[AGUA, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]]
        ),
        (
            [[AGUA, VACÍO, VACÍO],   
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]],

            [[VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO]]
        )
    )
        resultado = dispararEnPosición(estado, ("A", 1))
        self.assertEqual(resultado, NADA)
        self.assertEqual(estado, estado_esperado)

    def test_disparo_Primero_turno_DOS_TOCADO(self): #Esta vez empieza el turno DOS, disparo TOCADO
    
        estado = (
        (2, 2),
        [1],
        [DOS],  
        (
            [[BARCO, BARCO],
             [VACÍO, VACÍO]],

            [[VACÍO, VACÍO],
             [VACÍO, VACÍO]]
        ),
        (
            [[VACÍO, BARCO],
             [VACÍO, VACÍO]],

            [[VACÍO, VACÍO],
             [VACÍO, VACÍO]]
        )
    )

    
        estado_esperado = (
        (2, 2),
        [1],
        [UNO],
        (
            [[BARCO, BARCO],
             [VACÍO, VACÍO]],

            [[VACÍO, VACÍO],
             [VACÍO, VACÍO]]  
        ),
        (
            [[VACÍO, BARCO],
             [VACÍO, VACÍO]],

            [[VACÍO, BARCO],
             [VACÍO, VACÍO]]
        )
    )

    
        resultado = dispararEnPosición(estado, ("A", 2))
        self.assertEqual(resultado, TOCADO)
        self.assertEqual(estado, estado_esperado)



# Tests Ejercicio 5
class barcosEnGrilla_Test(unittest.TestCase):
    def test_varios_barcos_distintos_tamanios(self): # Varios barcos de distintos tamaños en una grilla con varios barcos de distintos tamaños
        grilla: Grilla = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                          [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, VACÍO]]
        
        barcosEsperados: list[BarcoEnGrilla] = [[('D',3), ('D',4)],
                                                [('B',6), ('B',5), ('B',4)],
                                                [('D',6), ('E',6)],
                                                [('D',1),('C',1), ('B',1)]]
        
        # Pensar! qué pasa si el orden de los barcos en la lista no es el mismo? respeta la especificación?
        self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
        self.assertEqual(grilla, [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                                  [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [BARCO, VACÍO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, VACÍO]])
        
    def test_tomado_muchos_barcos_distintos_distintas_posisiones(self): #Test distinto tmando mas barcos en distintas posiciones y distintos tamaños
        grilla: Grilla = [
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, BARCO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO,VACÍO]]
        
        barcosEsperados: list[BarcoEnGrilla] = [[('A', 1), ('B', 1), ('C', 1)], 
                                                [('B', 4), ('B', 5), ('B', 6)], 
                                                [('D', 2)], [('D', 3),('D', 4)], [('D', 6), ('E', 6)]]
    
        
        self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
        self.assertEqual(grilla, [
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, BARCO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO,VACÍO]])
    
    def test_solo_barcos_verticales_distintos(self): #Nuevo test con barcos de distintos tamaños unicamente ubicados verticalmente
         grilla: Grilla = [
        [VACÍO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [VACÍO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [BARCO, VACÍO, BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO,VACÍO]]

         barcosEsperados: list[BarcoEnGrilla] = [[('A', 3),('B',3),('C',3),('D',4)], 
                                                [('C', 1), ('D', 1), ('E', 1)], 
                                                [('A', 6), ('B', 6)],[('D', 6), ('E', 6)]]
         
         self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
         self.assertEqual(grilla,[
        [VACÍO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [VACÍO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [BARCO, VACÍO, BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, VACÍO, BARCO, VACÍO, VACÍO, BARCO, VACÍO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO,VACÍO]])
         

    def test_solo_barcos_horizontales_distintas_Pos_tamaños(self): #Nuevo test con barcos de distintos tamaños unicamente ubicados Horizontalmente
        
         grilla: Grilla = [
        [VACÍO, BARCO, BARCO, BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, BARCO],
        [BARCO, BARCO, BARCO, BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, BARCO, VACÍO, BARCO, BARCO, BARCO,VACÍO]]

         barcosEsperados: list[BarcoEnGrilla] = [[('A', 2),('A',3),('A',4)], 
                                                [('C', 1), ('C', 2), ('C', 3),('C',4)], [('B',6),('B',7)],
                                                [('E', 1), ('E', 2)],[('E', 3),('E',4),('E',5),('E', 6)]]
         
         self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
         self.assertEqual(grilla,[
        [VACÍO, BARCO, BARCO, BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, BARCO],
        [BARCO, BARCO, BARCO, BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [BARCO, BARCO, VACÍO, BARCO, BARCO, BARCO,VACÍO]])

    def test_barco_pegado_a_derecha(self): #unicamente este test se basa en verificar q anda el barco pegado a la derecha, ya q era algo que queriamos probar

         grilla: Grilla = [
        [VACÍO, BARCO, BARCO,BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, BARCO, BARCO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, VACÍO, BARCO, BARCO, VACÍO ,BARCO]]

         barcosEsperados: list[BarcoEnGrilla] = [[('A',2),('A',3),('A',4)], [('B',7),('C',7),('D',7),('E',7)],
                                                [('C', 1), ('D', 1), ('E', 1)], [('C',3),('C',4)],
                                                [('E',4),('E',5)]]
         
         self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
         self.assertEqual(grilla,[
        [VACÍO, BARCO, BARCO,BARCO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, BARCO, BARCO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO],
        [BARCO, VACÍO, VACÍO, BARCO, BARCO, VACÍO ,BARCO]])

    def test_invalido_por_cantidad_de_filas(self): #test para cubrir una de las ramas faltantes, invalido por la cant de filas
     grillaUnoLocal = [
        [BARCO, BARCO, VACÍO, VACÍO, VACÍO],  
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]
    ]

     grillaUnoOponente = [
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]
    ]

     grillaDosLocal = grillaUnoLocal
     grillaDosOponente = grillaUnoOponente

     estado = (
        (0, 5),        
        [2],
        [UNO],
        (grillaUnoLocal, grillaUnoOponente),
        (grillaDosLocal, grillaDosOponente)
    )

     self.assertFalse(esEstadoDeJuegoVálido(estado))

     self.assertEqual(
        estado,
        ((0,5), [2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
    )

    def test_invalido_por_cantidad_de_columnas(self): #test para cubrir la ultima rama faltante, invalido por la cant de columnas
     grillaUnoLocal = [
        [BARCO, BARCO, VACÍO, VACÍO, VACÍO],  
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]
    ]

     grillaUnoOponente = [
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
        [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]
    ]

     grillaDosLocal = grillaUnoLocal
     grillaDosOponente = grillaUnoOponente

     estado = (
        (3, -1),       
        [2],
        [UNO],
        (grillaUnoLocal, grillaUnoOponente),
        (grillaDosLocal, grillaDosOponente)
    )

     self.assertFalse(esEstadoDeJuegoVálido(estado))

     self.assertEqual(
        estado,
        ((3,-1), [2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
    )
     

#Test 6 (funcion extra del TP elJugadorConMejorPunteria)

class elJugadorConMejorPuntería_Test(unittest.TestCase):
    def test_base_enunciado_ganador_Jugador_DOS(self):
        
        grillaUnoLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                      [BARCO, AGUA, AGUA, VACÍO],
                      [BARCO, VACÍO, BARCO, AGUA],
                      [AGUA, VACÍO, BARCO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, AGUA, BARCO],
                         [VACÍO, AGUA, VACÍO, BARCO],
                         [VACÍO, VACÍO, VACÍO, AGUA],
                         [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[VACÍO, VACÍO, AGUA, BARCO],
                      [VACÍO, AGUA, VACÍO, BARCO],
                      [VACÍO, BARCO, BARCO, AGUA],
                      [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, AGUA, AGUA, VACÍO],
                         [BARCO, VACÍO, BARCO, AGUA],
                         [AGUA, VACÍO, VACÍO, VACÍO]]

        estado = ((4,4), [2,2], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        resultado = elJugadorConMejorPuntería(estado)
        self.assertEqual(resultado, DOS)


    def test_Gana_jugador_UNO(self):
        
        grillaUnoLocal = [[BARCO, VACÍO, VACÍO, VACÍO],
                      [BARCO, VACÍO, BARCO, VACÍO],
                      [BARCO, VACÍO, BARCO, AGUA],
                      [VACÍO, VACÍO, BARCO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, BARCO, BARCO],
                         [VACÍO, AGUA, VACÍO, VACÍO],
                         [VACÍO, BARCO, VACÍO, AGUA],
                         [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[VACÍO, BARCO, BARCO, BARCO],
                      [VACÍO, AGUA, VACÍO, VACÍO],
                      [BARCO, BARCO, BARCO, VACÍO],
                      [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, AGUA, BARCO, VACÍO],
                         [VACÍO, VACÍO, BARCO, AGUA],
                         [AGUA, AGUA, VACÍO, VACÍO]]

        estado = ((4,4), [3,3], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        resultado = elJugadorConMejorPuntería(estado)
        self.assertEqual(resultado, UNO)

    def test_Gana_jugador_DOS(self): # añadi este test donde gana el ugador dos 
        grillaUnoLocal = [[BARCO,BARCO,VACÍO,VACÍO,VACÍO],
                        [VACÍO,VACÍO,VACÍO,VACÍO,VACÍO],
                        [VACÍO,VACÍO,VACÍO,VACÍO,BARCO]]

        grillaUnoOponente = [[VACÍO,VACÍO,VACÍO,VACÍO,VACÍO],
                            [VACÍO,AGUA,VACÍO,VACÍO,VACÍO],
                            [VACÍO,VACÍO,VACÍO,VACÍO,VACÍO]]

        grillaDosLocal = [[VACÍO,VACÍO,BARCO,BARCO,VACÍO],
                         [VACÍO,VACÍO,VACÍO,VACÍO,VACÍO],
                          [VACÍO,VACÍO,VACÍO,VACÍO,VACÍO]]

        grillaDosOponente = [[BARCO,BARCO,VACÍO,VACÍO,VACÍO],
                            [VACÍO,VACÍO,VACÍO,VACÍO,VACÍO],
                             [VACÍO,VACÍO,VACÍO,VACÍO,BARCO]]
        
        estado = ((3,5), [3,2], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        resultado = elJugadorConMejorPuntería(estado)
        self.assertEqual(resultado, DOS)





    def test_Gana_jugador_UNO_4x4_barcos_4(self):
        
        grillaUnoLocal = [[BARCO, VACÍO, BARCO, VACÍO],
                      [BARCO, VACÍO, BARCO, VACÍO],
                      [BARCO, VACÍO, BARCO, AGUA],
                      [BARCO, VACÍO, BARCO, VACÍO]]

        grillaUnoOponente = [[VACÍO, VACÍO, BARCO, BARCO],
                         [VACÍO, AGUA, VACÍO, VACÍO],
                         [VACÍO, BARCO, VACÍO, AGUA],
                         [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosLocal = [[BARCO, BARCO, BARCO, BARCO],
                      [VACÍO, AGUA, VACÍO, VACÍO],
                      [BARCO, BARCO, BARCO, BARCO],
                      [AGUA, VACÍO, VACÍO, VACÍO]]

        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                         [VACÍO, AGUA, BARCO, VACÍO],
                         [VACÍO, VACÍO, BARCO, AGUA],
                         [AGUA, AGUA, VACÍO, VACÍO]]

        estado = ((4,4), [4,4], [UNO],
              (grillaUnoLocal, grillaUnoOponente),
              (grillaDosLocal, grillaDosOponente))

        resultado = elJugadorConMejorPuntería(estado)
        self.assertEqual(resultado, UNO)
    


if __name__ == '__main__':
     unittest.main(verbosity=1)

