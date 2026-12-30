# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.


# nom de la première apparition des perso
default nom_enf = 'Enfant'
default nom_nav = 'Homme'
default nom_cg = 'Homme'
default nom_cuisto = 'Homme'
default nom = 'nullos'
default nom_Ingrid = 'Inconnue'
default nom_cr = 'Inconnu'

# style de changement de texte
default pensée = False

init python:
    def italique_pensee(who, *args, **kwargs):
        if who is player and store.pensée:
            kwargs["what_italic"] = True
        return args, kwargs

    config.say_arguments_callback = italique_pensee

# niveau de love des perso
default love_G = 0
default love_A = 0
default love_S = 0

# affichage des images des personnages
image Jimmy = "images/Jimmy.png"
image Sylas = "images/Sylas.png"
image Gustav = "images/Gustav.png"
image Arthur = "images/Arthur.png"
image Philippe = "images/Philippe.png"
image Aaron = "images/Aaron.png"
image Ingrid = "images/Ingrid.png"


# affichage des images des lieux
image cave = Transform("images/Scene/Cave.png", fit='cover')


#Personnages principauxs
define player = Character("[nom]",color="#74569b")
define enf = Character("[nom_enf]", dynamic = True ,color = "#00ffff")
define nav = Character("[nom_nav]", dynamic = True, color = "#0040f0")
define capG = Character("[nom_cg]", color = "#00911d")
define poete = Character("Arthur", color = "#663f0f")
define cuisto = Character("[nom_cuisto]", color = "#d6dc2a")
define meuf = Character("[nom_Ingrid]", color = "#e07f00")
define capR = Character("[nom_cr]", color = "#bf0000")
define oizo = Character("Aamon", color = '#4c4c4c')

define homme2 = Character("Homme", color = "#f0518e")

$genre = None



# The game starts here.

label start_prologue:
    
    "Avant de commencer, nous aimerions en savoir en peu plus sur toi."
    $ nom = renpy.input("Comment t'appelles-tu ?")
    if not nom :
        jump choix_nom
    "Enchanté [nom]."    
    "Parfait, amuses toi bien !"
    jump debut_jeu

label choix_nom : 
    "Veuillez entrer un nom."
    $ nom = renpy.input("Comment t'appelles-tu ?")
    if not nom :
        jump choix_nom
    "Enchanté [nom]."    
    "Parfait, amuses toi bien !"
    jump debut_jeu


label debut_jeu :
    play music "audio/waves.mp3"
    
    scene cave with dissolve

    $pensée = True

    player """Les vagues frappent contre la coque du bateau, ce qui le fait tanguer de gauche à droite. Ce mouvement qui a le pouvoir de rendre certains malades, a plutôt pour effet de me bercer.

    Je reste tout de même concentré, et me fait discret dans ce lieu où je ne suis pas le bienvenue.

    Je me suis faufilé ici, sachant que ce navire est un bateau marchand appartenant à une firme prisée. Autrement dit, j’ai de grandes chances de trouver des choses de valeurs ici.
    
    Ceci étant dit, j’ai un mauvais pressentiment. Ce bateau est énorme, et l’équipage dessus l’est tout autant.
    
    Je suis stressé, et me crispe à chaque bruit de pas qui semble un peu trop proche.
    
    Pour me rassurer, il me faudrait un bon tonneau rempli d’épices qui se vendent à prix d’or à notre époque. Cette petite poudre destinée aux riches et qu’ils mettent dans leurs plats.
    
    Je suis à peu près sûr qu’ils s’en servent pour s’ennivrer.
    
    Je m’aventure à ouvrir le premier baril du jour. Je sens qu’il va me porter chance.
    
    Je sors le poignard que je garde toujours dans ma manche, et l’utilise pour soulever le couvercle.
    
    ...
    
    Je ne sais pas à quoi je m’attendais. Il n’y a rien de plus que du vin."""
    menu : 
        "Je ne peux rien en faire."
        "Goûter le vin":
            player "Quelle merveille. Dommage que je ne puisse rien en faire"
            player "Déçu, je poursuis ma route au milieu des tonneaux."
        "Passer son chemin":
            player "Déçu, je poursuis ma route au milieu des tonneaux."
    
    player """La calle grince, et des bruits de pas s’agitent au-dessus de ma tête. Je ne sais pas ce qui se passe ici. La seule chose que j’aimerais, c’est que ces marchands ne nous fassent pas couler bêtement au milieu de nulle part.
    
    Il ne manquerait plus que je sois pris au milieu d'un affrontement.
    
    Des cris se font entendre dans le navire. L’équipage est affolé, ce qui explique les bruits de pas que j’ai entendu plus tôt."""
    "..." "TOUS EN POSITION, NAVIRE ENNEMI EN APPROCHE !"

    player """Merde, il ne manquait plus que ça. Je dois bouger.

    Mais pour aller où ? Il n’y a que de l’eau autour de moi."""

    "..." "DES PIRATES ! ILS ARRIVENT !"

    player "Des pirates ? Oh non, ils vont tous nous tuer puis piller et couler ce bateau. Je dois sauver ma peau."

    menu :
        "Qu'est-ce que je fais ?"
        "Se cacher dans le tonneau ouvert.":
            jump tonneaux
        "Se cacher dans un coin de la pièce.":
            jump bateau


label tonneaux:
    player """Il a intérêt à vraiment me porter chance ce tonneau.
    
    Je retourne au pas de course auprès de ce tonneau rempli de vin.
    
    Je le fais basculer, et vide tout le liquide rouge.
    
    Et dire que personne ne goûtera à cette merveille.
    
    Pendant ce temps, le bateau tangue un peu plus, et des bruits de combats commencent.
    
    Ça y est, ils sont là.
    
    Je me dépêche de redresser le baril et me glisse dedans. J’essaye tant bien que mal de replacer le couvercle correctement.
    
    L’odeur du vin emplit mes narines. Je crois qu’en y réfléchissant bien, quitte à mourir, j'aimerais que ça soit dans du vin.

    Je patiente, et prie tous les dieux que je connais pour que personne ne me trouve et que je survive à cette journée.

    Malheureusement, j’entends des pas. Mais ils ne sont plus au-dessus de ma tête, ils s’approchent de ma position.

    Je me crispe, et ferme les yeux, comme si ça pouvait me permettre de mieux me cacher."""

    enf "J’ai trouvé la salle des vivres !"
    
    player """Cette voix ressemble à celle d’un enfant.
    
    Mais passons cette information. Comment ça la salle des vivres ?
    
    De toutes les salles des coffres de ce fichu bateau, il fallait que je tombe sur celle des vivres ? Je suis maudit(e)."""
    
    nav "Bien joué gamin, va chercher des bras pour transporter ça."

    player """L’enfant suit les instructions, et se précipite en dehors de la salle.
    
    Cependant, je ne suis pas seul pour autant. L’autre personne est toujours là
    
    J’entends ses pas lourds et lents. J’imagine qu’il doit scruter chaque recoin de cette pièce."""

    nav """Mmmmh...

    Qu’est-ce qui a mouillé le sol ?"""

    player "Oups, la boulette."

    nav "Du vin ?"

    player """Il se rapproche de mon emplacement.

    C’est la fin. Je vais y passer.
    
    J’aurais eu une belle vie. J’espère avoir une place au paradis."""

    enf "J’ai ramené du monde !"

    nav "Parfait, vous pouvez tout prendre ici."

    player """Merci petit, je t’en dois vraiment une.
    
    Les personnes qui viennent d’arriver déplacent les barils de la pièce.
    
    Mon habitacle bouge, on me déplace.
    
    Je tente de cacher ma surprise et de me faire silencieux, malgré mon incertitude quant à mon avenir dans ce monde."""

    homme2 "Celui-ci est lourd, il doit y avoir de la nourriture de qualité à l’intérieur."

    player "Il insinue que je suis gros c’est ça ?"

    nav "Parfait, notre cuisto pourra s’en occuper dès ce soir."

    player "Comment ça ce soir ? Je vais finir dans le ventre de ces pirates. Qu’ai-je fait pour mériter ça ?"

    menu :
        "Finir le prologue" :
            $chapitre1 = True
            call screen select_chapter
    return


label bateau:
    player """Pendant ce temps, le bateau tangue un peu plus, et des bruits de combats commencent.
    
    Ça y est, ils sont là.
    
    Je me précipite au fond de la pièce, et m’accroupis derrière les tonneaux."""

    enf "J’ai trouvé la salle des vivres !"

    player """Comment ça la salle des vivres ?

    De toutes les salles des coffres de ce fichu bateau, il fallait que je tombe sur celle des vivres ? Je suis maudit."""

    nav "Bien joué gamin, va chercher des bras pour transporter ça."

    player """L’enfant suit les instructions, et se précipite en dehors de la salle.
    
    Cependant, je ne suis pas seul pour autant. L’autre personne est toujours là.
    
    Il scrute la pièce de son regard aiguisé."""

    nav "Mmmmh..."

    player "Nos regards se croisent."

    nav "Sors de là."

    player "Je me lève. les mains en l’air."

    enf "J’ai ramené du monde !"

    nav """Parfait, vous pouvez tout prendre ici.
    
    Toi là bas, ne fait rien de stupide et tu pourras garder la vie sauve."""

    $pensée = False
    
    player "Oui monsieur."

    $pensée = True 

    player "En peu de temps, ils vident la salle, me laissant seul et vivant."

    menu :
        "Merci d'avoir joué au jeu !" :
            stop music
            $chapitre1 = True
            call screen select_chapter
    return
###Fin du jeu
