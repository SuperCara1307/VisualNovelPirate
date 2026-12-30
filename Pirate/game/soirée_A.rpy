
label soirée_Aaron :

    show Ingrid at right
    show Aaron

    $pensée = True

    player "Je me rends prudemment vers ce groupe que je ne connais pas encore. Je reste inquiet suite à l’animosité envers moi plus tôt."

    meuf "Regardez qui vient ramper à nos pieds finalement."

    menu :
        capR "Ne parle pas trop vite, il a sûrement calculé son arrivée et prévu de nous faire une proposition. "

        "Qu’est ce que ça m’apporterait de vous suivre ?":
            jump sur_de_soit

        "Je voulais seulement vous rencontrer.":
            $love_A -= 1
            jump rencontre_Aaron
 
label sur_de_soit :

    capG """Tu as l’air de savoir ce que tu veux.

    Mais je n’accepte pas n’importe qui avec moi et encore moins les girouettes.

    En réalité, je me fiche bien de ton soi-disant trésor. Je voulais m’amuser à énerver Gustav."""

    $pensée = False

    player "Votre seul passe temps est réellement de retrouver un autre bateau, tout ça pour taquiner son capitaine ?"

    capR "Oh mais j’ai bien d’autres passes temps."

    jump arrivé_Aamon

label rencontre_Aaron :

    capR """C’est tellement ennuyeux.

    Tu n’as vraiment rien d'intéressant pour moi ?"""

    $pensée = False

    player "Je ne pensais pas que vous seriez contre le fait de discuter."

    capR "Je ne suis pas contre, je veux seulement qu’il y ait un bénéfice pour moi à cela."

    jump arrivé_Aamon


label arrivé_Aamon :

    $pensée = True 

    player "Sur ces paroles, je sens un courant d’air, puis un oiseau atterrit sur son épaule."

    capR "Voyons ce que tu m’as apporté de beau Aamon."

    player "Dans le bec du perroquet, se trouve un collier orné d’une pierre que je connais bien."

    $pensée = False 

    player "Mais c'est..."

    menu : 
        capR "C’est un bien joli collier que tu as là. Aurait-il de la valeur à tes yeux ?"
        "Dire la vérité sur son importance pour l’équipage" :
            jump collier_important

        "Bluffer et rester impassible" :
            $love_A += 1
            jump bluff_collier

label collier_important :

    player "Pitié, j’ai besoin de ce collier. Je vais me faire tuer si je le perds."

    capR "Oh vraiment !?"

    meuf "Capitaine, vous devriez le jeter à la mer, ainsi, il sautera pour le récupérer et bye bye [nom]."

    capR "Ingrid, fais moi plaisir et laisse nous. J’aimerais discuter sans perturbation."

    hide Ingrid

    menu :
        capR "Répond maintenant, quelle est la valeur de cet objet pour toi ?"

        "Il est précieux":
                jump précieux

        "C'est juste un kayou":
            jump juste_kayou

label précieux :

    player """Il me permet d’être ici, alors oui il a de la valeur.

    Sans lui je ne sais pas si je serais toujours en vie ici."""

    jump suite_discu_Aaron

label juste_kayou :

    player "En réalité, c’est juste une pierre quelconque. Je n’y tiens pas plus que ça, elle est simplement jolie. Mais c’est mon billet pour rester ici, alors je ne peux pas me permettre de m’en séparer."

    jump suite_discu_Aaron


label bluff_collier :

    player "Ce n’est rien. "

    capR "Vraiment ? Il m’a pourtant semblé entendre que c’était la clé d’un trésor."

    player "C’est mauvais de se fier aux bruits de couloir. Des fois les personnes déforment la réalité pour leur bon plaisir."

    capR "Et c’est le cas ici ?"

    player "Allez savoir…"

    capR """Je t’aime bien toi.

    Tu sais quoi, je vais garder ton joli bijoux. Ça te fera un prétexte pour venir me voir."""

    player "Si ces bruits de couloirs se révèlent vrais, vous n’avez pas peur qu’il m’arrive malheur ?"

    meuf "Ce serait plutôt une bonne nouvelle je trouve."

    capR "Ingrid, va voir ailleur si j'y suis."

    meuf "Mais capitaine..."

    capR "Maintenant."

    hide Ingrid

    jump suite_discu_Aaron


label suite_discu_Aaron :

    capR """Je pense que tu te trompes.

    Connaissant Gustav, s’il t’a gardé c’est qu’il t’apprécie un minimum. Il fonctionne comme un gamin, si tu ne fais pas parti de ses copains, tu ne restes pas sur son bateau, peu importe quelle belle promesse de trésor tu peux lui faire."""

    player "Et pourquoi je devrais vous croire ?"

    capR """Premièrement, il se trouve que je connais mieux Gustav que toi. 

    Et deuxièmement, peu importe que tu me crois ou non, je veux seulement m’amuser un peu. C’est pourquoi je vais garder ton beau collier."""

    player "Ne faites pas ça."

    capR """Et pourtant je le fais.

    Si tu as un minimum confiance en cet équipage, tu resteras là. Dénonce-moi si tu veux, je m’en fiche bien.

    Et si tu le veux bien, ça te fera un prétexte pour venir sur mon navire."""

    player "Mais pourquoi absolument vouloir que je vienne ?"

    capR "En partie parce que ça embêtera Gustav. Et ensuite, je ne sais pas, j’ai l’impression que tu ne dis pas tout, et ça m’intrigue."

    player "C’est vraiment la meilleure raison pour que je ne vous suive pas."

    capR """Très bien, je répondrais à la question de ton choix si ça peut influencer ta décision.

    Mais fait attention, c’est une question, pas une de plus."""

    jump discussion_A


label discussion_A :

    menu :
        "Interroger sur sa relation avec Gustav.":
            $love_A += 1
            jump relation_g_a
            
        "Demander son intérêt pour le trésor.":
            jump trésor_Aaron

        "Questionner sur son perroquet.":
            $love_A += 2
            jump perroquet

        "Ne pas poser de question.":
            $love_A -= 1
            jump no_question

label relation_g_a :

    player "Sylas m’a dit qu’à une époque vous faisiez partie du même équipage avec le Capitaine. Est ce que votre relation était la même qu'aujourd'hui ?"

    capR """J’ai connu mieux comme question, mais si c’est ce que tu veux savoir, soit.

    Ma relation avec Gustav peut se résumer en trois actes.

    Premièrement, nous étions deux mousses sur un bateau. Tous les deux très différents, il a toujours baigné dans le monde de la piraterie, tandis que moi je cherchais seulement une alternative à la vie que je connaissais. Nous étions doués et naturellement une amitié et une rivalité s’est tissée entre nous. Tout le monde nous faisait confiance, presque autant qu’à notre capitaine.

    Ensuite nous avons eu un différent… 

    Ça a dégradé notre relation, et beaucoup se sont rangés du côté de Gustav. Je me suis résolu à les quitter pour former mon propre équipage.

    Et enfin nous voilà, je crois que je suis à moitié pardonné. Nous ne sommes plus tout à fait amis, mais sommes redevenus de bon rivaux qui savent faire la part des choses."""

    player "Je crois que vous avez oublié une partie de la réponse."

    capR "Comment ça ?"

    player "C’était quoi exactement ce différent ?"

    capR "On avait dit une seule question, ton quota est épuisé."

    player "Mais c’est vous qui oubliez des morceaux de l’histoire."

    capR "Ce n’est pas si intéressant de toute façon."

    player "Si ça a fracturé votre amitié, c’est forcément que c’est important."

    capR "Ce n’était rien."

    player "Raison de plus pour le dire."

    capR "Tu sais que ta répartie est vraiment épuisante ?"

    player "Je m’en fiche éperdument."

    capR "*soupire* Ce n’est qu’une affaire de pirate banale. On s’est battu pour un trésor. "

    player "Vraiment ?"

    capR "Je n'aurais aucun intérêt à te mentir."

    player "Je ne vous connais pas assez pour pouvoir vous croire."

    capR "Raison de plus pour venir apprendre à me connaître."

    if love_A > 2 :
        player "J’y réfléchirais."

    else :
        "Dans vos rêves."

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter


label trésor_Aaron :

    player "Etes vous réellement intéressé par le trésor ?"

    capR """C’est vraiment ça ta question ?

    Je te laisse une chance de reposer ta question."""

    player """Non c’est mon choix.

    Vous avez dit que vous étiez là pour taquiner le Capitaine. De même pour le fait de me vouloir sur votre bateau. Vous dites faire ça pour vous amuser, mais au fond, avouez que vous voulez juste le trésor."""

    capR """Tu connais encore mal les pirates on dirait.

    Beaucoup croient que la définition de pirate c’est : “Individu sans scrupules, qui s'enrichit aux dépens d'autrui.” Mais quand on est dans le milieu, on se rend vite compte que ce n’est pas si simple.

    Donc si ta deuxième question est : “Pourquoi être devenu pirate ?”. Voici ma réponse.

    La liberté."""

    player "Je ne pensais pas vous énerver avec cette question. "

    menu :
        capR "Et pourtant tu l’as fait."

        "S'excuser":
            jump excuses_Aaron

        "Partir" :
            $love_A -= 1
            jump bad_end_Aaron


label excuses_Aaron :
    player """Excusez-moi.

    Vous avez raison, je ne connais le monde des pirates que depuis peu. Je n’ai peut-être pas fait l’effort de voir au-delà de mes préjugés.

    Je ne vous connais pas, je ne peux pas me permettre de vous juger de la sorte. Ça ne se reproduira plus."""

    capR """Y a intérêt. 

    Laisse moi tranquille, j’ai besoin de me détendre seul."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter


label bad_end_Aaron :

    $pensée = True

    player """Je me retourne et m'en vais.

    Personne ne cherche à me retenir."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter


label perroquet :

    player "Vous avez un beau perroquet."

    capR """Je sais, on lui dit souvent.

    Alors quelle est ta question ?"""

    player "C’est ça ma question."

    capR "Pardon ?"

    player "Parlez-moi de votre perroquet."

    capR """Ouah… Je ne m’attendais pas à ça. 

    C’est un excellent choix !

    Le Baron Aamon est un Psittrichas de Pesquet. Il est extrêmement intelligent. C’est de loin l’ami qui me comprend le mieux. 

    Parfois je considère que c’est lui le capitaine du navire. Il mérite tout ce qu’on peut lui offrir.

    Je l’ai trouvé quand j'étais jeune. Blessé, il ne pouvait plus voler et était traqué. Je l’ai récupéré, caché et protégé jusqu’à ce qu’il aille mieux. 

    C’est le seul de son espèce à vivre dans cette région. J’ai dû faire de nombreuses recherches avant de savoir qu’il venait en réalité de l’autre côté de la planète."""

    player """Votre histoire est formidable.

    Mais comment un perroquet peut être capitaine d’un bateau pirate ?"""

    capR """Il est le membre principal de l’équipage. Si son instinct lui dicte quelque chose, on le suit à la lettre. 

    Et puis tu serais surpris de savoir à quel point cet animal est plus humain que certains Hommes dans ce monde."""

    player "Malheureusement je vous crois sur parole."

    oizo "AMI"

    capR "Je crois qu’il t’aime bien."

    player "C’est réciproque. Même si j’aurais préféré qu’il ne me vole pas mon collier."

    capR """Tu devras venir le récupérer toi-même si tu y tiens tant.

    On est donc amené à se revoir. Je suis certain que le Baron Aamon en est ravi."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter


label no_question :

    player "Je ne veux pas poser de question."

    capR "Comment ça ?"

    player "Je ne suis pas intéressé par cette proposition."

    capR "Dommage. Moi qui me faisait un plaisir d’avoir un peu de distraction. Il faut croire que je me suis trompé."

    player "Vous voulez bien me rendre mon collier maintenant ?"

    capR """Laisse moi réfléchir…

    Non.

    Tu as encore jusqu’à notre départ pour changer d’avis. """

    player "Je ne changerais pas d’avis."

    capR "Dans ce cas, tu perdras ton collier. Tant pis pour toi."

    player "Mais…"

    capR "Si tu ne veux pas me parler d’autre chose que ce collier, je te laisse disposer."

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter



