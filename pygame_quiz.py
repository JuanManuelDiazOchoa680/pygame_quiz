import pygame
import random

pygame.init()
ANCHO = 800
ALTO = 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
reloj = pygame.time.Clock()

velocidad = 30


arboles_x = [100, 350, 600]
ancho_arbol = 30

negro = (0, 0, 0)


nubes = [
    [50, 100],
    [200, 60],
    [400, 130],
    [650, 70]
]
ancho_nube = 50
alto_nube = 50

hojas1 = [
    [100, 300],
    [50, 350],
    [150, 250],
    [200, 300],
    [250, 350],
    [300, 250],
    [350, 300],
    [400, 350],
    [450, 250],
    [500, 300],
    [550, 350],
    [600, 250],
    [650, 300],
    [700, 350],
    [750, 250],
    [800, 300]
]

hojas2 = [
    [100, 300],
    [50, 350],
    [150, 250],
    [200, 300],
    [250, 350],
    [300, 250],
    [350, 300],
    [400, 350],
    [450, 250],
    [500, 300],
    [550, 350],
    [600, 250],
    [650, 300],
    [700, 350],
    [750, 250],
    [800, 300]
]
    
ancho_hoja = 200
alto_hoja = 200

ancho_hoja_2 = 100
alto_hoja_2 = 100

hojas_x = [100, 200, 300, 400, 500, 600, 700, 800]

humo_particulas = []

CHIMENEA_X = 305
CHIMENEA_Y = 300

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # --- LÓGICA DE MOVIMIENTO HACIA LA DERECHA ---

    
    for i in range(len(arboles_x)):
        arboles_x[i] += velocidad
        if arboles_x[i] > ANCHO:
            arboles_x[i] = -ancho_arbol - random.randint(0, 50)


    for i in range(len(nubes)):
        nubes[i][0] += velocidad
      
        if nubes[i][0] > ANCHO:
            nubes[i][0] = -ancho_nube - random.randint(0, 100)
            nubes[i][1] = random.randint(40, 150)

    for i in range(len(hojas1)):
        hojas1[i][0] += velocidad
        if hojas1[i][0] > ANCHO:
            hojas1[i][0] = -ancho_hoja - random.randint(0, 50)
            hojas1[i][1] = random.randint(250, 350)

    for i in range(len(hojas2)):
        hojas2[i][0] += velocidad
        if hojas2[i][0] > ANCHO:
            hojas2[i][0] = -ancho_hoja_2 - random.randint(0, 50)
            hojas2[i][1] = random.randint(250, 350)


    # --- DIBUJO ---
    ventana.fill((100, 100, 255))  # Cielo
    
    # Suelo
    pygame.draw.rect(ventana, (0, 255, 0), (0, 465, ANCHO, 200))  
    pygame.draw.rect(ventana, (255, 100, 0), (0, 500, ANCHO, 200))  

    # Dibujar Árboles
    for ax in arboles_x:
        pygame.draw.rect(ventana, (139, 69, 19), (ax, 264, ancho_arbol, 200))  

    # Dibujar Hojas
    for hoja in hojas1:
        pygame.draw.circle(ventana, (0, 255, 0), (hoja[0], hoja[1]), 50)

    for hoja in hojas2:
        pygame.draw.circle(ventana, (0, 200, 0), (hoja[0], hoja[1]), 25)

    # Tren XD
    pygame.draw.rect(ventana, (255, 0, 0), (250, 400, 250, 50))  
    pygame.draw.circle(ventana, (0, 0, 0), (300, 450), 20)  
    pygame.draw.circle(ventana, (0, 0, 0), (375, 450), 20)  
    pygame.draw.circle(ventana, (0, 0, 0), (450, 450), 20)  
    pygame.draw.rect(ventana, (255, 100, 0), (225, 350, 200, 50))  
    pygame.draw.polygon(ventana, (255, 0, 0), [(205, 440), (220, 400), (235, 400), (235, 440)])  
    pygame.draw.rect(ventana, (255, 0, 0), (300, 300, 20, 50))  
    pygame.draw.rect(ventana, (255, 0, 0), (380, 340, 120, 60))
    pygame.draw.rect(ventana, (255, 0, 0), (370, 250, 130, 20))
    pygame.draw.rect(ventana, (255, 0, 0), (390, 230, 90, 20))
    pygame.draw.rect(ventana, (255, 0, 0), (395, 270, 10, 70))
    pygame.draw.rect(ventana, (255, 0, 0), (470, 270, 10, 70))

    # Dibujar Nubes
    for nube in nubes:
        pygame.draw.rect(ventana, (255, 255, 255), [nube[0], nube[1], ancho_nube, alto_nube])


    #humo
    if random.randint(1, 3) == 1:
        humo_particulas.append([CHIMENEA_X, CHIMENEA_Y, random.randint(5, 10)])

    for particula in humo_particulas[:]: 
        particula[1] -= 2                    
        particula[0] += random.uniform(1, 3) 
        particula[2] -= 0.1                  

        
        if particula[2] <= 0:
            humo_particulas.remove(particula)

    for particula in humo_particulas:
        pygame.draw.circle(ventana, (220, 220, 220), (int(particula[0]), int(particula[1])), int(particula[2]))

    texto = pygame.font.SysFont("Arial", 35, True, True)
    texto_renderizado = texto.render("JUAN MANUEL", True, negro)
    ventana.blit(texto_renderizado, (240, 350))


    pygame.display.flip()
    reloj.tick(60) 

pygame.quit()


