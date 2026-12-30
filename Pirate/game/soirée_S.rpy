
label soirée_Sylas :

    $pensée = True

    show Arthur
    show Philippe at right
    show Jimmy at left

    player """Je marche en direction du petit groupe assis un peu à l'écart. Ils ont l'air de jouer ? Philippe et Arthur s'affrontent à un jeu qui m'est inconnu. Ils retirent des bâtonnets de bois chacun leur tour, ça à pas l'air vraiment dur.

    Néanmoins avec Arthur qui à déjà bien bu ça ressemble plutôt à des gamins qui jouent sans règles."""

    $pensée = False

    player "Arthur est vraiment en état de jouer ? Philippe m'a l'air bien avantagé. "

    enf "C'est encore plus drôle comme ça, Arthur fait n'importe quoi, c'est hilarant. "

    $pensée = True

    player """Arthur murmure des trucs inaudible pendant qu'il se concentre comme il peut sur le soit disant jeu

    Du coin de l'œil j'aperçois Sylas qui se tient debout accoudé à la rambarde le regard dirigé vers nous."""

    hide Philippe
    show Sylas at right

    menu : 
        "Rejoindre Sylas":
            jump discussion_S
        "Le laisser tranqille et jouer avec les autres":
            jump soirée_équipage



label discussion_S :

    hide Jimmy
    hide Arthur
    show Sylas at center

    player "Je marche jusqu'à Sylas, m'accoudant à côté de lui."

    $pensée = False

    player "Ils ont l'air de bien s'amuser. Tu ne joues pas avec eux ?"

    menu : 
        nav "Je profite de l'air frais et je les surveille. Tu ne voulais pas jouer avec eux ? "

        "Je préfère ta compagnie, j'espère que je ne m'impose pas ?":
            $love_S += 1
            jump compagnie
        "Je n’en n’avais pas spécialement envie. On est bien au calme ici.":
            jump calme


label compagnie :

    nav """Oh, euh...

    Non, ta présence ne me dérange pas."""

    if love_S > 4 :
        nav "Au contraire. C'est plutôt reposant de passer du temps avec toi. Ça change du brouhaha récurrent sur le bateau dès qu'on pose un pied sur le pont. "

    jump etoiles

label calme :

    nav "Oui c'est plus calme ici. "

    jump etoiles


label etoiles :

    $pensée = True

    player "Je lève la tête, mes yeux suivant la large traînée blanche qui se dessine dans la nuit."

    $pensée = False

    player "On voit si bien les étoiles."

    $pensée = True 

    player "Il lève la tête suivant mon regard, un sourire sur les lèvres."

    nav "Tu les observes souvent ?"

    $pensée = False

    player "Ça m'arrive. Mon grand-père m'en à appris beaucoup sur ce qu'il y a au-dessus de nos têtes. J'ai toujours trouvé ça passionnant. "

    nav "Vraiment ? Ton grand-père est un homme bon. "

    player "Tu aimes aussi regarder les étoiles ?"

    if love_S <= 1 :
        nav "Oui."

    else : 
        nav """Elles me guident la nuit pour me repérer sur l'eau.

        J'ai passé des années à les observer, à apprendre à les connaître. C'est un peu comme si elles étaient membres de l'équipage. 

        Euh... Tu dois trouver ça ridicule. Oublies."""

        player "Non pas du tout. Je te comprends. Elles ont une présence réconfortante. "

        nav "Réconfortante oui..."

    show Jimmy at left 

    $pensée = True

    player "Jimmy nous interrompt en appelant Sylas d'un air désespéré"

    enf """Sylas !!!

    Phillipe est trop fort j'arrive pas à le battre ça m’énerve. Tu veux pas venir lui mettre une raclée ?"""

    player "Sylas rigole doucement un air légèrement attendri à la vue de Jimmy."

    nav "J'arrive"

    menu :
        nav "[nom], tu te joins à nous ?"

        "Je suis fatigué, je préfère rentrer me coucher. ":
            $love_S -= 1
            $fin_courte_S = True
            jump fin_courte_S

        "Avec plaisir.":
            $love_S += 1
            jump jeu_Sylas

label fin_courte_S :
    nav "Pas de problème, repose toi bien."

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter
    return

    
label jeu_Sylas :

    show Philippe at right

    player "Je rejoins le petit groupe avec Sylas. Arthur est allongé par terre en train de dormir à côté de Philippe et Jimmy. Il a vraiment poussé sur la boisson celui-là."

    nav """Bon Philippe, désolé pour ce qui va suivre mais j'ai une requête très spécifique de Jimmy. Si je reprends ses mots, je dois "te mettre une raclée". """

    player """Sylas s'assoit en face de Philippe et ils mettent en place les bâtonnets de bois.

    Je m'assois par terre à côté de Jimmy pour regarder Phillipe et Sylas jouer.

    Je les vois retirer des bâtons chacun leur tour et la partie se termine lorsqu'il n'en reste plus qu'un en jeu. C'était plutôt rapide. Jimmy se lève et saute de joie"""

    enf "Sylas t'es vraiment trop fort !"

    player "Sylas rigole et me regarde."

    nav "Tu veux apprendre à jouer [nom] ?"

    $pensée = False

    player "Pourquoi pas. Phillipe ça te va si je prends ta place ? "

    $pensée = True

    player """Philippe hoche la tête et se lève. Il donne un coup de pied à Arthur pour le réveiller et le ramène dans les dortoir en le traînant par le bras, sans doute pour le coucher dans son hamac

    Je m'assoie en face de Sylas, Jimmy attentif à nos côtés"""

    hide Philippe

    nav "Tu verras [nom], c'est très simple."

    call jeu_batonnets(niveau_ordi=0.5, adversaire="Sylas")
    "TEST : je suis revenue dans le chapitre."
    if _return:
        jump gagné_S1
    else:
        jump perdu_S1

label gagné_S1 :
    nav "Je m'attendais pas à ce que tu remportes ta première partie. Bien joué."

    enf "Trop fort [nom] !!"

    nav "Une revanche ?"

    player "Refuser ne serait qu'admettre une défaite sans essayer."

    jump défi


label perdu_S1 :
    nav "Maintenant que t'a compris, tu veux en faire une pour de vrai ?"

    enf "J'ai espoir en toi [nom] !"

    nav "Pour le côté stratégique, ce ne sont que des maths. Suffit de comprendre le truc et tu gagnes tout le temps. A moins de tomber en face de quelqu'un qui connaît aussi la stratégie."

    jump défi

label défi :
    enf """Attendez ! Vous voulez pas rendre ça amusant ? 

    Le gagnant donne un gage au perdant ! """

    $pensée = False

    player "Euh..."

    nav "Oui pourquoi pas. [nom] ça te va ? Tu n'es pas obligé."

    player "Non c'est bon. D'accord."

    call jeu_batonnets(adversaire="Sylas")

    if _return:
        jump gagné_S2
    else:
        jump perdu_S2

label gagné_S2 :
    nav "Bon, je m'avoue vaincu... Bien joué [nom]."

    enf "Je le savais ! T'es trop fort ! Le gage maintenant !!"

    $pensée = False

    player "Euh.. J'y ai pas vraiment réfléchi."

    $pensée = True 

    player "Avant que je ne poursuive ma réflexion, Gustav, au loin, interpelle Jimmy"

    enf "Mince, je dois y aller. [nom] tu me diras ce que tu lui a fait faire hein ? "

    hide Jimmy

    player "Il part en trottinant, nous laissant plus que tous les deux assis l'un en face de l'autre."

    nav "Alors, ce gage ?"

    $pensée = False

    player "Laisse moi réfléchir..."

    menu :
        "Demain tu fera la cuisine a ma place":
            jump gage_cuisine

        "Apprends moi tout ce que tu sais sur les étoiles":
            $love_S += 2
            jump gage_étoiles

label perdu_S2:
    enf "Nannn !!!"

    player "Rhaa je comprends pas la logique du jeu."

    nav "Ca viendra éventuellement un jour."

    enf "Le gage maintenant !"

    $pensée = True

    player "Sylas réfléchi pendant un court moment."

    nav "Jusqu'à ce qu'on trouve le trésor, tu devra cartographier avec moi."

    player "Cartographier ? Mais j'y connais rien."

    nav "Je t'apprendrais ne t'inquiète pas."

    enf "Nannn mais c'est super ennuyant comme gage ! Sylas t'es pas drôle."

    nav """Et t'aurais voulu que je dise quoi petit génie pour pas rendre mon gage "ennuyant" ?"""

    enf "Bah je sais pas, demander à faire un bisou ou un truc du genre. C'est pas ce que font les adultes quand ils se donnent des gages ?"

    $pensée = False

    player "Quoi !?"

    $pensée = True 

    player """Avant que je me l'interdise, des images m'apparaissent en tête et mes joues virent au rouge

    Sylas reste muet un court instant avant de se racler la gorge. Le bout de ses oreilles virent au rouge"""

    nav "Jimmy, tu ne peux pas imposer ce genre de choses aux gens. C'est entrer de force dans l'intimité. "

    enf "Mais je suis sûr que [nom] aurait voulu ! Regarde comment il est rouge !"

    player "Mon dieu Jimmy je vais t'étriper"

    $pensée = False

    player "La... cartographie me va très bien. "

    nav "Allez Jimmy, c'est le temps d'aller se coucher maintenant."

    enf "Comme vous êtes ennuyants... "

    $pensée = True

    player """Je les regarde s'en aller, Sylas me faisant un bref signe de la main avant de disparaître avec Jimmy dans les dortoirs.

    Je reste là sur le pont les yeux dirigé sur les étoiles un air pensif. Au bout de quelques minutes je pars rejoindre Jimmy pour aller dormir moi aussi."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter
    return


label gage_cuisine :

    nav "Pas de problème. Ça fait un bail que je n'ai pas mis les mains à la pâte pour faire à manger, Philippe sera le premier étonné de me voir en cuisine.  "

    enf "[nom] !"

    show Jimmy at left

    $pensée = True

    player "Jimmy reviens vers nous en courant manquant de trébucher sur son passage."

    enf "Alors c'était quoi ce gage ?"

    $pensée = False

    player "Corvée de cuisine. Si on meurt intoxiqué pendant les prochains jours c'est de la faute de Sylas !"

    nav "Je te ferais dire que je cuisine très bien."

    player "On verra ça."

    enf "T'a intérêt parce que jusqu'ici la cuisine de [nom] et de Philippe est difficilement reprochable."

    player "Oui je sais je sais je cuisine comme un pro."

    jump fin_gagné

    

label gage_étoiles :

    $pensée = True

    player """Sylas me regarde les yeux écarquillés sans dire un mot.

    Je sens mes joues se réchauffer malgré moi. Je dévie le regard, honteux d'avoir proposé ça."""

    $pensée = False

    player "..."

    $pensée = True

    player "Son regard s'attendrit et un sourire se forme sur ses lèvres."

    nav """Avec plaisir [nom].

    Par contre, "tout ce que je sais" risque d'être un peu long. """

    $pensée = False

    player "On a pas qu'une nuit devant nous."

    nav "Est-ce un sous-entendu pour qu'on se voit chaque nuit ?"

    $pensée = True 

    player "Mon cerveau fait un court circuit à ses mots. Formulé comme ça..."

    $pensée = False

    player """...
    Peut-être."""

    nav "J'espère que tu comprends dans quoi tu t'es embarqué, je ne prends jamais un enseignement à la légère. "

    player "J'espère bien."

    enf "[nom] !"

    show Jimmy at left

    $pensée = True

    player "Jimmy reviens vers nous en courant manquant de trébucher sur son passage"

    enf "Alors c'était quoi ce gage ?"

    $pensée = False

    player "Euh..."

    $pensée = True

    player """Mon dieu que c'est embarrassant

    Sylas ayant probablement vu ma réaction réponds à ma place un sourire au lèvres"""

    nav "[nom] m'a demandé de faire une horrible grimace."

    enf "Quoi ? Je veux la voir aussi moi !!"

    nav "Essaye d'abord de gagner au jeu."

    enf "C'est pas juste !!!"

    player "J'ébouriffe les cheveux de Jimmy affectueusement."

    $pensée = False

    player "Je te donnerais des conseils pour le battre t'inquiète pas."

    jump fin_gagné

label fin_gagné :
    nav "Bon allez, au lit maintenant."

    player "Je vais raccompagner Jimmy et me coucher aussi."

    nav "Merci [nom]. Reposez vous bien tous les deux."

    $pensée = True 

    player "Jimmy commence déjà à courir en direction des dortoirs"

    nav "J'ai passé une agréable soirée en ta compagnie. "

    player """Sur ces mots il s'en va, rejoignant son bureau à côté de la cabine du capitaine.

    Je rejoins Jimmy et on se couche tous les deux épuisé de la soirée."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter
    return






label soirée_équipage :

    hide Sylas

    player "Dis Jimmy, tu veux pas m'apprendre à jouer ?"

    enf "Si tu veux mais viens pas pleurer si tu te prends une raclée."

    player "T'inquiète pas ça risque pas d'arriver."

    hide Arthur
    show Jimmy at center

    call jeu_batonnets(niveau_ordi=0.2, adversaire="Jimmy")

    show Arthur at left

    poete "A mon tour de jouer avec [nom] !"


    enf "[nom] si t'arrive à perdre contre Arthur alors qu'il est saoul, je pense qu'on ne peux plus rien faire pour toi là."

    poete "Le gagnant à le droit de donner un gage à l'autre. Ça te va ? T'façon je ne te donne pas le choix, poupée."
    
    enf "Ce qu'il peut être lourd avec deux verres dans le sang... Bonne chance [nom]."

    hide Jimmy
    show Arthur at center

    call jeu_batonnets(niveau_ordi=0.5, adversaire="Arthur")

    if _return:
        jump gagné_A
    else:
        jump perdu_A


label gagné_A :
    poete "Alors, t'as quoi comme gage en réserve pour moi ? Dis moi n'importe quoi et je le ferai. Le gage peut être fait plus tard si besoin... "

    poete "Dans un endroit... plus calme."

    show Jimmy at left

    enf "Ew."

    player "Ton gage c'est de partir te coucher. T'en a eu assez pour aujourd'hui. "

    poete "Quoi ?!"

    enf "Dans ta face le poète."

    $pensée = True
    player "Il se lève titubant et se rapproche de moi"

    hide Jimmy

    poete "Allez [nom]... On sait tous que t'en a pas envie au fond. T'es juste trop timide pour l'admettre"

    player "Je recule d'un pas. Son haleine qui empeste l'alcool m'arrive jusqu'aux narines."

    $pensée = False
    player "Respecte ton gage et cause pas plus de problème, t'es pas conscient de ce que tu fais, tu as trop bu."

    $pensée = True
    player "Il continue d'avancer et attrape mon poignet"

    poete "C'est tellement touchant de vouloir prendre autant soin de moi... Mais tu sais, moi aussi je veux prendre soin de toi. Je veux jus-"

    jump fin_equipage

label perdu_A :
    poete "[nom], [nom], [nom]..."

    poete "Qu'est ce que je vais bien pouvoir te faire faire ?"

    $pensée = True
    player "Son sourire en coin ne me dis rien qui vaille"

    poete "Trouvé ! Tu vas me laisser tes lèvres le temps d'un soupir."

    $pensée = False
    player "Hein ?"

    poete "Fait pas l'innocent. Je le reformule si tu veux."

    poete "Tu dois m'embrasser."

    $pensée = True
    player "Je le regarde les yeux écarquillés. Je sais pas si c'est de l'appréhension ou de la peur mais ça me prends au ventre."
    
    $pensée = False
    player "Je vais pas faire ça Arthur."

    $pensée = True
    player "Il se lève et marche vers moi en titubant."

    poete "On sait tous les deux que t'en rêve depuis que t'es arrivé sur le bateau [nom]. Dans tous les cas, c'est un gage. Tu es obligé de le faire."
    
    poete "Et puis n'en fais pas tout un drame."

    player "Je recule d'un pas. Son haleine qui empeste l'alcool m'arrive jusqu'aux narines. Il me stoppe en m’attrapant le poignet fermement."

    poete "Ce n'est qu'un chaste baisé, à moins que tu veuilles plus ? Mais je crains qu'il faudra s'isoler pour éviter de choquer les plus jeunes."

    poete "Allez fais pas le tim-"

    jump fin_equipage

label fin_equipage :
    player "Une main se pose sur son épaule la serrant fermement. C'est Sylas."

    show Sylas at right

    nav "Assez pour ce soir Artur. Ne me fais pas répéter."

    player "Malgré son insistance, l'autorité de Sylas passe avant et Arthur lâche mon poignet."

    nav "Je vais le ramener."

    hide Arthur
    hide Sylas
    
    player "Avant que je puisse le remercier, il est déjà parti, traînant Arthur avec lui."

    show Jimmy at left

    enf "Arthur est vraiment allé loin. C'est pour ça que je déteste l'alcool. On vient seulement de me prouver encore une fois à quel point c'est négatif."

    enf "Je vais aller me coucher maintenant."

    $pensée = False
    player "Je viens avec toi."

    $pensée = True
    player "On salue Philippe et part tout les deux se coucher."


    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter
    return
    