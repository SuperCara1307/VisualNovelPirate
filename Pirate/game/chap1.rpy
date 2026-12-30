

label start_chap1:
    $pensée = True
    player """Le silence est retombé
    Je suis toujours dans mon tonneau de vin, attendant la mort."""

    player "Une lumière vive illumine mes yeux quand le baril s’ouvre."

    show Jimmy
    #image salle 

    enf "..."

    $pensée = False

    player "S’il te plaît, ne me mange pas."

    enf "Quoi ?"

    player "Ne me faites pas de mal et je saurai me rendre utile. Je le promets."

    enf "D’accord, je ne dirai rien si tu me donnes quelque chose en retour."

    $pensée = True

    player """Je cherche un mensonge à dire.

    La seule chose que j’ai sur moi sont mes vêtements imprégnés de vin et mon collier"""

    $pensée = False

    player "Mon collier..."

    enf """Fais voir !

    C'est précieux ?"""

    player "Evidemment ! Il est très précieux et vient d’une île cachée."

    enf "Donne le moi et je te ferai descendre sur la prochaine île."

    $pensée = True

    player "Je lui tends le collier."

    player "Mais au dernier moment, j’ai un doute et le reprends."

    $pensée = False

    player "Attends ! Je peux vraiment te faire confiance ?"

    enf "Bien sûr. Je suis la personne la plus fiable sur ce bateau."

    player "Un bateau pirate..."

    enf "Tu oserais remettre en question la parole d’un enfant ?"

    player "Est-ce que j’ai vraiment le choix de toute façon ?"

    enf "…"

    enf "Non."

    player "Bon, d’accord"

    $pensée = True

    player "Je lui donne finalement le collier et il referme le tonneau."

    hide Jimmy
    #hide salle

    enf "A la prochaine !"

    $pensée = False

    player "Attends !"

    player "Tu pourras me donner à manger si le voyage est trop long ?"

    enf "Ne t’inquiète pas, ce ne sera pas long."

    $pensée = True

    player """Pas long ?

    J’imagine qu’ils veulent faire une pause après leur pillage.

    Des bruits de pas résonnent dans la salle. Je retiens mon souffle pour ne pas me faire repérer."""

    capG "C’est celui-là ?"

    player "Faites qu’il ne parle pas de mon baril."

    show Gustav 
    show Jimmy at left
    #image salle

    capG "Bonjour toi."

    player "Oh non !"

    capG "Une petite voix m’a dit que tu pouvais avoir quelque chose d'intéressant pour nous."

    capG "Sors de là."

    player "Je fais ce qu’il dit et me rends compte que mes vêtements sont imprégnés de vin."

    $pensée = False

    player "Qui êtes-vous ?"

    capG """C’est moi qui pose les questions, Dionysos.

    Parle-moi de ce fameux bijou."""

    player "Je ne sais vraiment pas de quoi vous parlez."

    capG "Ne traite pas mon équipage de menteur et réponds-moi vite avant que je m’énerve."

    player "Je..." 

    $pensée = True

    player "Je fixe le collier qu’il a dans la main et me remémore l’endroit où je l’ai trouvé."

    jump souvenir

label souvenir:

    #image plage

    player """Aux premières lueurs du soleil, alors que je me promenais sur la plage, je suis tombé sur de belles pierres.

    Une pierre avait la forme d’un cœur; je l’ai ramassée et en ai fait un collier.

    Cette pierre n’a rien de précieux, excepté peut-être sa forme"""

    jump mensonge

label mensonge:

    show Gustav 
    show Jimmy at left
    #image salle

    player "Je vais devoir inventer un sacré bon mensonge pour m’en sortir."

    menu :
        "Quand ?"
        "La semaine dernière":
            $quand ="La semaine dernière"

        "Dans mon enfance":
            $quand ="Dans ton enfance"

        "A la mort de mes parents":
            $quand ="A la mort de tes parents"

    menu : 
        "Qui ?"
        "Mon voisin":
            $qui = "ton voisin"
        "Un inconnu":
            $qui = "un inconnu"
        "Une sirène":
            $qui = "une sirène"

    menu :
        "Où ?"
        "Sur la plage de Kacadoua":
            $ou = "sur la plage de Kacadoua"

        "Aux portes du château Poudularre":
            $ou = "aux portes du château Poudularre"

        "Dans la grotte Yvafertoonoar":
            $ou = "dans la grotte Yvafertoonoar"

    menu :
        "Quoi ?"
        "Kayou":
            $quoi = "Kayou"
        "Kayou":
            $quoi = "Kayou"
        "Kayou":
            $quoi = "Kayou"

    enf "[quand], [qui] a trouvé un Kayou [ou] et te l'a donné ?"

    $pensée = False

    player "Oui, c’est ça !"

    capG "Un caillou ?"

    player "Non, LE Kayou. C’est en allant [ou] que vous en trouverez encore plus. C’est très précieux."

    capG "Haha. Parfait, tu vas pouvoir nous mener là-bas."

    player "Quoi !?"

    $pensée = True

    player "Il me rend le collier le lançant sur moi."

    $nom_cg = "Capitaine Gustav"

    capG "Je suis le capitaine Gustav. Bienvenue dans l’équipage."

    $pensée = False

    player "Je suis vraiment désolé, je suis très mauvais en orientation, mon aide ne sera sûrement..."

    $pensée = True

    player "L’homme passe un bras autour de mes épaules."
    
    capG "Ne t’inquiète pas, nous avons le meilleur navigateur de cette mer. Avec vous deux, il n'y a aucun doute sur notre réussite."

    hide Jimmy

    player """Nous sortons de la réserve dans laquelle j’étais caché.

    Tous les yeux sur le pont se tournent vers nous, et nous nous rapprochons d’un homme blond aux traits fins.

    Il se tourne vers nous avec un visage indéchiffrable."""

    show Sylas at right

    $nom_nav = "Sylas"

    capG "Sylas ! Mon cher ami, je te présente..."

    capG "Comment tu t’appelles déjà ?"

    $pensée = False

    player "Je suis [nom]."

    capG "Oui, donc [nom] a une partie du trésor Kayou. Ensemble, vous allez nous mener vers ce grand trésor !"

    nav """Je vois.

    Et où se trouve ce trésor alors ?"""

    player "Et bien... C’est assez embarrassant..."

    capG "Tu disais que [qui] l’avait trouvé [ou]."

    player "Oui ! Exactement !"

    nav """Allons dans ma cabine pour discuter de ça plus en détail.

    Et on va te fournir des vêtements propres."""

    $pensée = True

    player "Je baisse les yeux vers mes habits toujours pleins de vin."

    capG """Mais oui, bien sûr.

    Arthur !!!"""

    nav "Je vais préparer les cartes."

    hide Sylas

    show Arthur at right

    poete "Je suis là capitaine. Voulez-vous que je vous récite le nouveau poème que j’ai écrit ?"

    capG "Pas besoin Arthur. Il faut seulement des vêtements pour notre nouvel ami."

    poete "Vous êtes sûr ? Je parle de (Sujet moderne) dans mon nouveau chef-d'œuvre."

    capG "Je ne comprends rien à ce que tu racontes. Fais ce que je te demande."

    menu :
        "Demander à Arthur de réciter son poème" :
            jump tg_arthur
        "Demander à Arthur de trouver des vêtements" :
            jump tg_arthur


label tg_arthur :

    capG """Assez perdu de temps. Nous profiterons de tout cet art quand nous serons en route.

    [nom], suis moi. Arthur, rejoins-nous au bureau de Sylas."""

    hide Arthur

    menu :
        player "Nous nous dirigeons à l’autre bout du navire."
        "Combler le silence":
            $love_G += 1
            jump question_gustav
        
        "Rester silencieux":
            jump cabine_Sylas

label question_gustav:
    
    $pensée = False

    player "Qu’est-ce que vous allez faire de moi ?"

    capG "Tu vas nous aider à trouver le fameux trésor dont tu nous as parlé évidemment."

    player "Non, je veux dire après. Vous allez me faire du mal ?"

    capG """Quoi ? Jamais de la vie. Si tu ne fais de mal à personne, aucune raison qu’on te fasse quoi que ce soit.

    On n’a pas une politique de violence sans raison ici."""

    player "Oh… Je ne m’attendais pas à ça."

    capG "Pirate ne veut pas dire monstre."

    jump cabine_Sylas


label cabine_Sylas:

    $pensée = True

    show Sylas at right

    player """Nous arrivons dans la cabine de Sylas où il est penché sur des cartes.

    Au même moment, on toque à la porte et le poète nous rejoint en courant avec des vêtements dans les bras."""

    show Arthur at left

    capG """Parfaitement dans les temps mon cher Arthur. 

    [nom] va te changer dans la pièce d’à côté et on pourra enfin commencer."""

    player """J’enfile vite les habits qu’on m’a donnés. Ils ne sont pas à ma taille, mais peu importe.

    Je m’attendais à ce que ces pirates soient des sauvages. Mais au final, ils sont peut-être juste avares et pas foncièrement méchants.
    
    Je rejoins finalement les deux pirates qui m’attendaient. Ils sont tous les deux penchés sur la table centrale de la pièce où sont posées les cartes."""

    hide Arthur

    nav """Gustav m’a répété ce que tu lui avais raconté. J’ai repéré une zone géographique où pourrait être le trésor.

    J’ai besoin que tu indiques plus précisément où il faut aller."""

    #image carte
    #minimap carte pour selectionner une ile

    capG "Super ! Je vais donner les ordres sur la direction à suivre !"

    hide Gustav
    show Sylas at center

    nav """*soupire*

    Je n’avais jamais entendu parler de ce trésor auparavant.

    Il y a intérêt à ce qu’il n’y ait pas de problèmes durant le voyage."""

    menu :
        "Conseiller Sylas de faire des recherches" :
            $love_S += 1
            jump conseil_Sylas

        "Ne pas s'inquiéter":
            $love_S -= 1
            jump c_ok

label conseil_Sylas:

    nav """Je vais m’appuyer sur mes recherches pour avoir plus d’informations.
    
    Il est possible que je te solicite si jamais tu as plus de détails à me donner."""

    menu :
        "Le remercier":
            $love_S += 1
            jump remerciement
        
        "Nous avons des connaissances suffisantes":
            $love_S -= 1
            jump arrogant


label remerciement:

    nav """C’est mon rôle de navigateur.

    Je ne peux pas prendre le risque de mettre tout le monde en danger pour rien."""

    jump arrivé_Jimmy


label arrogant:

    nav "Je préfère avoir des indices concrets plutôt que de te croire sur parole."

    jump arrivé_Jimmy


label c_ok:
    nav """Si tu le dis, j’imagine que je dois te croire.

    Sache tout de même que le chemin pour aller là-bas est dangereux.

    J’ose espérer que tu ne nous emmènes pas là-bas pour rien."""

    jump arrivé_Jimmy


label arrivé_Jimmy:

    player "On toque à la porte."

    show Jimmy at left

    enf """Salut !
    Le capitaine m’a demandé de te montrer où tu allais dormir."""

    $pensée = False

    player """Merci. Je te suis.
    Au revoir Sylas."""

    hide Sylas
    show Jimmy at center

    $pensée = True

    player "Je suis l’enfant au lieu des couchages."

    $pensée = False

    player "Et donc, comment es-tu arrivé sur ce bateau ?"

    enf "C’est pas tes affaires."

    player """D’accord…

    Je peux au moins connaître ton nom ?"""

    enf """ Tu peux m’appeler Chef.

    Je te préviens, j’ai peut-être l’air d’être un gamin, mais je suis indispensable ici.

    Alors ne t’avise pas de te croire tout permis."""

    player "Euh… Je…"

    show Arthur at left
    show Philippe at right

    poete "Voyons Jimmy, ne fais pas peur à notre nouvelle recrue."

    $nom_enf = "Jimmy"

    enf "Mais il vous manipule tous pour que vous l'aimiez bien."

    poete """Ne te fais pas de soucis, tu seras toujours notre préféré.

    Je crois qu’il est temps de se présenter de façon officielle.

    Je suis Arthur, un grand poète moderne. Tu as déjà fait la rencontre de Jimmy, notre jeune garnement. Et voici Philippe, le cuisinier du navire.""" 

    $nom_cuisto = 'Philippe'

    cuisto "*Salue avec sa main*"

    player "Enchanté."

    menu : 
        "Les interroger sur leurs intérêts.":
            jump equipage

        "Demander à Arthur de réciter son poème de plus tôt.":
            jump poeme

label equipage :

    player "J'aimerais bien en apprendre plus sur vous."

    poete "Parle nous plutôt de toi."

    hide Jimmy
    hide Philippe

    #image cadre noir

    $activité = renpy.input("Qu’est ce que le vrai toi fait durant son temps libre ?")
    
    if not activité :
        jump choix_activité
    poete "Je vois [activité]"

    #hide cadre noir
    show Jimmy
    show Philippe at right

    enf """Mais de quoi vous parlez ?

    Je savais qu'il était bizarre"""

    jump fin_chap1

label choix_activité : 

    poete "Allez, dit le moi."
    $activité = renpy.input("Qu’est ce que le vrai toi fait durant son temps libre ?")
    
    if not activité :
        jump choix_activité
    poete "Je vois [activité]"

    #hide cadre noir
    show Jimmy
    show Philippe at right

    enf """Mais de quoi vous parlez ?
    Je savais qu'il était bizarre"""

    jump fin_chap1


label poeme :

    poete "(poème à venir)"

    enf "Pourquoi tu écris toujours des poèmes sur des choses bizarres que personne ne comprend ?"

    poete "Le mystère, c’est toute la beauté de mon art."

    jump fin_chap1


label fin_chap1 :

    enf "Parlez de ce que vous voulez, mais ne me réveillez pas, je vais me coucher."

    player "Ta couchette est proche de celle-ci ?"

    enf "C’est celle juste au-dessus, comme ça, je peux te surveiller."

    poete """Tu as raison Jimmy, il se fait tard.

    Vient Philippe, allons nous coucher."""

    player "Bonne nuit à tous."

    hide Jimmy
    hide Philippe
    hide Arthur


    $pensée = True

    player """Je m’installe dans mon hamac, et repense à la journée que je viens de passer.
    
    Je ne suis pas si mal tombée. Le seul problème est le mensonge que j’ai inventé. Comment m’en sortir ?"""

    menu :
        "Finir le chapitre 1" :
            $chapitre2 = True
            call screen select_chapter
    return












