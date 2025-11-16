import cv2
import numpy as np
from matplotlib import pyplot as plt

img1_color = cv2.imread(r"C:\Users\leona\Downloads\Pontos_correlacao\imagem3.jpg")
img2_color = cv2.imread(r"C:\Users\leona\Downloads\Pontos_correlacao\imagem4.jpg")

if img1_color is None or img2_color is None:
    print("❌ Erro ao carregar as imagens. Verifique os caminhos.")
    exit()

img1_gray = cv2.cvtColor(img1_color, cv2.COLOR_BGR2GRAY)
img2_gray = cv2.cvtColor(img2_color, cv2.COLOR_BGR2GRAY)

orb = cv2.ORB_create(nfeatures=2000)

keypoints1, descriptors1 = orb.detectAndCompute(img1_gray, None)
keypoints2, descriptors2 = orb.detectAndCompute(img2_gray, None)

print(f"🔹 Pontos detectados: {len(keypoints1)} na imagem 1, {len(keypoints2)} na imagem 2")

bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = bf.match(descriptors1, descriptors2)

matches = sorted(matches, key=lambda x: x.distance)

num_matches_to_draw = 80  
img_matches = cv2.drawMatches(
    img1_color, keypoints1,
    img2_color, keypoints2,
    matches[:num_matches_to_draw], None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
)

plt.figure(figsize=(18, 9))
plt.imshow(cv2.cvtColor(img_matches, cv2.COLOR_BGR2RGB))  
plt.title("Pontos de correspondência entre as imagens (ORB)")
plt.axis('off')
plt.show()

cv2.imwrite(r"C:\Users\leona\Downloads\Pontos_correlacao\correlacao_resultado_colorido.jpg", img_matches)
print("✅ Resultado salvo como correlacao_resultado_colorido.jpg")

good_matches = [m for m in matches if m.distance < 50]
print(f"🔍 Pontos de boa correspondência: {len(good_matches)}")

if len(good_matches) > 40:
    print("✅ As imagens provavelmente são do mesmo local!")
else:
    print("⚠️ As imagens parecem ser de locais diferentes.")
