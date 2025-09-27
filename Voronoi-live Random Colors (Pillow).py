from PIL import Image
import random, math

# Define a largura e altura da imagem
w, h = 400, 400

# Cria uma nova imagem RGB
img = Image.new("RGB", (w, h))

# Gera 20 pontos aleatórios. Cada ponto é uma tupla: 
# (coordenada_x, coordenada_y, (cor_r, cor_g, cor_b))
points = [
    (random.randint(0, w), 
     random.randint(0, h), 
     (random.randint(0, 255), 
      random.randint(0, 255), 
      random.randint(0, 255))) 
    for _ in range(20)
]

# Itera sobre cada pixel da imagem
for y in range(h):
    for x in range(w):
        # Encontra o ponto mais próximo (closest) usando a distância quadrática
        # key=lambda p: (p[0]-x)**2 + (p[1]-y)**2 calcula a distância quadrática
        # entre o pixel atual (x, y) e o ponto p
        closest = min(points, key=lambda p: (p[0]-x)**2 + (p[1]-y)**2)
        
        # Define a cor do pixel atual (x, y) com a cor do ponto mais próximo (closest[2] é a cor RGB)
        img.putpixel((x, y), closest[2])

# Exibe a imagem gerada (um diagrama de Voronoi)
img.show()