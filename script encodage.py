from PIL import Image #importation du module pillow
from tkinter import Tk, filedialog #importation du module tkinter

'''
    cette fonction permet de cacher une image dans une autre par le principe de stéganographie
    ou on fusionne les 6 premiers bit de point fort avec les deux premiers bit de points for d'un
    pixel de l'image à cacher ce qui permet de perdre très peut de qualité de l'image tous en conservant
    les donnés de l'image a cacher. Après avoir remplaacer tout les pixel la nouvelle image est afficher
    et enregistré sur le pc
'''

def cacher_images(): 
    tab_pR = [0] #tableau de la valeur R du pixel de l'image principale
    tab_pG = [0] #tableau de la valeur G du pixel de l'image principale
    tab_pB = [0] #tableau de la valeur B du pixel de l'image principale
    
    tab_cR = [0] #tableau de la valeur R du pixel de l'image cachee
    tab_cG = [0] #tableau de la valeur G du pixel de l'image cachee
    tab_cB = [0] #tableau de la valeur B du pixel de l'image cachee
    
    color = (0,0,0) # tuple des couleur RGB
    
    fenetre = Tk() #appel la fenetre de tkinter
    fenetre.withdraw() #masque la fenetre de tkinter car elle s'affiche par défaut
    
    #crée une chemin de la selection de l'image fait par l'utilisateur 
    chemin_image_principale = filedialog.askopenfilename(title="Sélectionnez l'image principale", filetypes=[("Fichiers image", "*.jpg;*.jpeg;*.png;*.gif")])
    chemin_image_cachee = filedialog.askopenfilename(title="Sélectionnez l'image à cacher", filetypes=[("Fichiers image", "*.jpg;*.jpeg;*.png;*.gif")])
    
    #crée les variable : img_principale et img_principale, qui sont reconnu comme des Images grace aux chemins qui ont étés récupérés precédement
    img_principale = Image.open(chemin_image_principale)
    img_cachee = Image.open(chemin_image_cachee)
    
    
    #convertie les images en RGB afin de récuperer leurs donnés
    img_principale = img_principale.convert("RGB")
    img_cachee = img_cachee.convert("RGB")
    
    for x in range(img_principale.width): #parcours de la longeur de l'image principale
        for y in range(img_principale.height): #parcours de la hauteur de l'image principale
            #R
            tab_pR = (bin(img_principale.getpixel((x, y))[0])[2:]) #convetie le pixel de l'image principale et retire les deux premiers élément qui sont 0b
            tab_pR = tab_pR.zfill(8) #remplace les bit manquant du pixel cachee par des zero pour fait 1oct
            tab_cR = (bin(img_cachee.getpixel((x, y))[0])[2:]) #convetie le pixel de l'image cachee et retire les deux premiers élément qui sont 0b
            tab_cR = tab_cR.zfill(8) #remplace les bit manquant du pixel principale par des zero pour fait 1oct
            tab_pR = tab_pR[:6] + tab_cR[:2] # fusionne les 6 premiers bit du pixel principale avec les 2 premier de point faible du pixel cachee
            
            #G
            tab_pG = (bin(img_principale.getpixel((x, y))[1])[2:])
            tab_pG = tab_pG.zfill(8)
            tab_cG = (bin(img_cachee.getpixel((x, y))[1])[2:])
            tab_cG = tab_cG.zfill(8)
            tab_pG = tab_pG[:6] + tab_cG[:2]
            
            #B
            tab_pB = (bin(img_principale.getpixel((x, y))[2])[2:])
            tab_pB = tab_pB.zfill(8)
            tab_cB = (bin(img_cachee.getpixel((x, y))[2])[2:])
            tab_cB = tab_cB.zfill(8)
            tab_pB = tab_pB[:6] + tab_cB[:2]
            
            color = (int(tab_pR,2), int(tab_pG,2), int(tab_pB,2)) #crée un variable tuple "color" qui converti en décimal et stoque les valeur RGB du pixel principale
            img_principale.putpixel((x, y), (color)) #remplace la couleur du pixel en x,y par la nouvelle couleur
    img_principale.save("image_cachee.png") #enregistre l'image stéganografié sur l'ordinateur
    img_principale.show() #affiche l'image stéganografié

cacher_images() #appel la fonction "cacher_images"

