from PIL import Image #importation du module pillow
from tkinter import Tk, filedialog #importation du module tkinter

def decodage():
    
    tab_dR = [0] #tableau de la valeur R du pixel de l'image à décoder
    tab_dG = [0] #tableau de la valeur G du pixel de l'image à décoder
    tab_dB = [0] #tableau de la valeur B du pixel de l'image à décoder
    
    color = (0,0,0) # tuple des couleur RGB
    
    fenetre = Tk()
    fenetre.withdraw()
    
    chemin_image_decodee = filedialog.askopenfilename(title="Sélectionnez l'image à décoder", filetypes=[("Fichiers image", "*.jpg;*.jpeg;*.png;*.gif")])
    img_decodee = Image.open(chemin_image_decodee) #charge l'image grace au chemin "img_decodee"
    img_decodee = img_decodee.convert("RGB") #convertie l'image en RGB pour récupérer leurs donnés
    

    for x in range(img_decodee.width): #parcours de la longeur de l'image principale
        for y in range(img_decodee.height): #parcours de la hauteur de l'image principale
            
            #R
            tab_dR = (bin(img_decodee.getpixel((x, y))[0])[2:]) #convetie le pixel de l'image principale et retire les deux premiers élément qui sont 0b
            tab_dR = tab_dR.zfill(8) #remplace les bit manquant du pixel décodé par des zero pour fait 1oct
            tab_dR = tab_dR[6:] + "000000" #ajoute 6x "0" pour finir l'oct
            #G
            tab_dG = (bin(img_decodee.getpixel((x, y))[1])[2:]) 
            tab_dG = tab_dG.zfill(8)
            tab_dG = tab_dG[6:] + "000000" 
            #B
            tab_dB = (bin(img_decodee.getpixel((x, y))[2])[2:]) 
            tab_dB = tab_dB.zfill(8)
            tab_dB = tab_dB[6:] + "000000" 
            
            color = (int(tab_dR,2), int(tab_dG,2), int(tab_dB,2)) #crée un variable tuple "color" qui converti en décimal et stoque les valeur RGB du pixel principale
            img_decodee.putpixel((x, y), (color)) #remplace la couleur du pixel en x,y par la nouvelle couleur
    img_decodee.save("image_decodee.png") #enregistre l'image décodé sur l'ordinateur
    img_decodee.show() #affiche l'image décodé

    
decodage()