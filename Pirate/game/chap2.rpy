
label start_chap2:

    $pensée = False

    show Philippe

    player """Tu te rends compte !? L’autre jour je n’ai même pas pu en placer une. Tout le monde était tellement agité que je n’ai pas eu le temps de leur dire que je ne savais pas faire de nœud de cabestan.
    
    Et tu vas me demander : “Mais comment tu as fait [nom] ?”.
    
    Et bien j’ai tiré la corde de toutes mes forces et leur ai crié d’attendre.
    
    Mais tu vas le deviner, personne ne m’entendait avec le vent qu’il y avait. 
    
    Heureusement pour moi, Jimmy m’a aidé. Il est arrivé et j’ai continué à tirer pendant qu’il faisait le nœud à ma place.
    
    Il disait qu’il me surveillerait et je crois qu’en effet, il le fait plutôt bien.
    
    Et c’est pour ça qu’on m’a demandé de venir en cuisine, pour éviter de blesser quelqu’un à cause de mon ignorance."""

    cuisto "..."

    player "Ne t’inquiète pas. Je ne m’y connais pas en noeud de marin, mais je sais éplucher des pommes de terre."

    cuisto "..."

    $pensée = True

    player "Philippe est toujours très investi dans son travail. C’est très inspirant de pouvoir discuter avec quelqu’un comme lui."

    enf "NAVIRE DES FOUS EN VU !"

    $pensée = False

    player "Les fous ?"

    cuisto "..."

    player "Je vais voir ce qu’il se passe."

    hide Philippe

    $pensée = True

    show Aaron
    show Ingrid at right

    player "En poussant la porte des cuisines qui mène au pont, je tombe nez à nez avec une femme que je n’avais jamais vu auparavant."

    meuf "Wow, t’es qui toi ? Un nouveau ?"

    $pensée = False

    player "Bonjour... Vous êtes ?"

    $pensée = True

    player "J’ai la sensation qu’un regard un peu trop soutenu et je suis mort."

    capR "Qu’as-tu trouvé de beau Ingrid ?"

    $nom_Ingrid = "Ingrid"

    meuf "Un nouveau minable de leur équipage je crois bien."

    menu : 
        capR "Ce minable a peut-être un nom et une fonction qu’il pourrait partager avec un équipage bien plus remarquable que celui-ci."
        "Tout ceci est un malentendu." :

            meuf "Oui, je suis certaine qu’il n’est bon qu’à nettoyer les pots de chambre."

            capG "Il nous est bien plus utile que tu ne le seras jamais en tout cas."

            jump arrivé_gus

        "Tout va très bien sur ce bateau" :
            $love_G += 1

            meuf "Encore quelqu’un à le botte de ce stupide Capitaine Guignol."

            capG "C’est Gustav."

            jump arrivé_gus            


label arrivé_gus :

    show Gustav at left

    capR "Ca y est tu sors de ta cachette."

    capG "Tu comprendras que je n’avais pas prévu de t’accueillir aujourd’hui."

    capR """J’avais envoyé une lettre pourtant.

    Oups, elle a dû se perdre en route."""

    capG "La prochaine fois fait en sorte qu’elle me parvienne."

    capR """Seulement s’il y a une prochaine fois.

    C’est un miracle que ce bateau n'ait pas coulé.

    Entre un capitaine simplet, un poète délirant et un enfant, je crois que la seule chose qui fait que ce bateau tient encore sur l’eau, c’est grâce à votre navigateur.

    Vous avez de la chance. Il a beau avoir de grandes ambitions, il ne veut toujours pas rejoindre mon équipage. Franchement il ne voit pas tout ce qu’il manque."""

    capG "Je t’interdis de parler de mon équipage de cette façon."

    capR "Et pourtant je le fais."

    capG """Je n’aime pas du tout ton petit jeu.

    Viens en aux faits. Qu’est ce que vous faites ici ?"""

    meuf "On vient s’amuser comme d’habitude."

    hide Aaron
    show Jimmy

    enf "On n’a pas le temps de s’amuser sale garce. On est très occupé en ce moment."

    meuf "Ah oui ? Occupé à quoi exactement ? Jouer à la poupée ?"

    enf "Et bien figurez-vous qu’on est sur la trace d’un grand trésor."

    meuf "Un trésor ? Dit m’en plus."

    enf "Tout ça c’est grâce à [nom] il connaît son emplacement et va nous-y mener. Personne n’en a jamais entendu parler. On sera forcément les premiers à le découvrir."

    player """Tout à coup, tous les yeux sont sur moi. Je ne suis pas certain que Jimmy était censé en dire autant.

    Les regards changent et la tension monte. Ce qui devait être une petite visite pour nous ennuyer devient un rendez-vous à enjeux."""

    hide Jimmy
    show Aaron

    capR """Gustav...

    Tu comptes garder ce trésor pour toi ?"""

    capG "Qu’est ce que tu voudrais que j’en fasse d’autre ? Mon équipage en a besoin."

    capR "Oui bien sûr et moi je suis le roi des Caraïbes."

    capG "Qu’est ce que tu insinues ?"

    capR "Tu sais pertinemment que tu fais ça par égoïsme."

    capG """Moi égoïste ? C’est la meilleure !

    C’est pas moi qui prend les gens de haut sans raison !"""

    player "Le ton monte de plus en plus. Je ne sais pas où me mettre."

    nav "[nom]"

    hide Aaron
    hide Gustav
    hide Ingrid
    show Sylas

    nav "Il vaut mieux les laisser finir leur dispute."

    $pensée = False

    player "C’est vraiment une bonne idée ?"

    nav "Ne t’inquiète pas, c'est une habitude entre eux. Suis moi dans un coin tranquille."

    #image nouvelle salle

    nav "Comme t'a pu le voir, ils agissent comme des gosses a chaque fois qu'ils se voient. Aaron et Gustav étaient inséparables à l'époque mais ils se sont éloignés à cause de certains évènements… tragiques."

    $nom_cr = 'Aaron'
    player "Tragiques ?"

    nav """C'est pas vraiment à moi de t'en parler. Tu demanderas à Gustav si la curiosité te démange.

    Bref. Jimmy qui crie sur tous les toits que tu as l'emplacement d'un trésor en tête ne faisait pas partie de mes plans. Ça complique un peu les choses. Aaron peut être aussi cupide que Gustav parfois. Il va probablement essayer de te récupérer. De force ou non."""

    player "De force… ?"

    nav """Au mieux, un enlèvement bien ficelé. Au pire, ils s'en prennent à un des membres de l'équipage pour faire du chantage. Connaissant Aaron, je ne peux pas écarter la deuxième option. 
    
    Excuse-moi de te tracasser comme ça. Gustav à l'air de t’apprécier donc tu devrais pas te faire trop de soucis. Il ne te laissera pas partir de si tôt. D'autant plus que tu risques de nous ramener un gros pactole."""

    if love_S >= 0 :
        nav "Je garderais un œil sur toi dans tous les cas."

    $choixA = False
    $choixB = False
    jump discussion_Sylas
    

label discussion_Sylas :
    menu :
        "Tu connaissais Aaron et Gustav à l'époque où ils étaient encore en bons termes ?" if not choixA :
            $love_S += 1
            $choixA = True
            jump relation_a_g

        "Aaron a déjà fait du chantage avec l'équipage de Gustav dans le passé ?" if not choixB :
            $choixB = True
            jump a_chantage

        "Tu penses pas qu'on devrait retourner sur le pont maintenant ?" :
            $love_S -= 1
            jump fin_interactionS

label relation_a_g :

    nav """J'ai connu Gustav assez tard, ils se connaissaient déjà depuis 2 ou 3 ans je dirais. Ils se sont rencontrés à bord d'un bateau sur lequel ils avaient tous les deux embarqué illégalement. J'en sais pas vraiment plus. 
   
    A l'époque, je travaillais pour une poissonnerie. Je tenais un stand sur les quais. 
    
    J'ai jamais vraiment apprécié ce travail mais il fallait bien payer les factures. 
    
    J'ai rencontré Gustav dans un bar au port et on à échangé des bières pendant toute la soirée. 
    
    C'est vraiment un bon gars.

    Il a vite fini par me proposer de le rejoindre pour être son navigateur quand je lui ai parlé de ma passion pour la cartographie. Son rafiot et son équipage étaient minables mais j'en pouvais plus de vendre de la poiscaille sur le port. 

    J’ai rencontré Aaron là bas. C'était des sacrés tête brulées à eux deux.

    Depuis qu'ils se sont séparés, même si Aaron et Gustav s'apprécient toujours au fond, Aaron à pris des décisions que je ne cautionne pas. Tu ferais mieux de te méfier de lui. """

    if not choixB :
        jump discussion_Sylas
    
    elif choixA and choixB :
        jump avant_soirée


label a_chantage :

    nav """Une fois oui. Comme tu peux le deviner, ça ne s'est pas super bien passé. Gustav lui à pardonné. Il a trop bon cœur celui-là… Des fois je me demande si ça lui arrive d'avoir de la rancœur envers quelqu'un. 

    Bon… Tout ça pour dire que tu devrais te faire discret. Tout le monde va se détendre et boire un coup ce soir mais fait quand même attention à tes arrières. """

    player "Merci, je ferais attention. "

    nav "Pas de problème."

    if not choixA :
        jump discussion_Sylas
    
    elif choixA and choixB :
        jump avant_soirée



label fin_interactionS :
    nav "Avant de rejoindre les autres, fais- toi discret. On n'a pas besoin de plus de grabuge ce soir."

    hide Sylas

    jump soirée


label avant_soirée :

    nav "Tu devrais rejoindre les autres maintenant. Tu t'investis bien sur le navire, t'as mérité un peu de repos."
   
    player "Tu ne viens pas ?"

    nav """Les fêtes bruyantes avec trop d'alcool ne m'ont jamais trop attirées. Je viendrais quand même dans un moment pour voir si tout va bien. C'est pas avec 1 fût de bière dans le ventre que Gustav va veiller sur toi. 
    
    Si tu as des problèmes, viens m’en parler.
    
    Allez, file maintenant. """

    hide Sylas

    jump soirée


label soirée :

    $pensée = True

    player "Comme annoncé, le soir venu, tout le monde était déjà saoul."

    show Arthur
    show Jimmy at left

    enf "Les adultes sont vraiment désespérants, pourquoi c’est moi qui doit m’occuper d’eux dans ces moments là ?"

    poete """Raaaaah, ne fais pas cette tête, je suis certain que toi aussi tu t’éclates ! 

    Et puis si ça ne te plait vraiment pas, tu ferais bien de ne jamais aller en boite !"""

    enf "En quoi ? "

    poete "Hahaha, laisse tomber."

    enf "*soupire*"

    menu :
        enf "[nom], ça va toi ?"

        "L'alcool est vite monté à la tête" :
            jump saoul

        "Etre raisonnable était la bonne solution" :
            jump zero_verre

label saoul :

    $pensée = False

    player "Je vais parfaitement bien, j’ai simplement bû 2 ou 3 verres."

    enf "Mouais… Avoue que c’était plutôt 6 ou 7, ou plus."

    player "T’y es presque :)"

    enf "Je ne sais même pas pourquoi je me soucie de toi, tu es comme les autres."

    player "Allez, reste là Jimmy. La fête est moins drôle sans toi."

    enf "Je préfère aller avec Philippe. C’est lui le moins insupportable de tous."

    player "Pourquoi tu ne m’aimes paaaaaaaaas ?"

    enf "C’est pas que je ne t’aimes pas, c’est que je me méfie."

    player "T’es trop mignon."

    menu :
        poete "Moi aussi ? Tu me trouves mignon ?"

        "oui" :
            jump poete_cute

        "non" :
            jump poete_no_cute

label poete_cute :

    enf "Pfff, je m’en vais moi."
    
    hide Jimmy

    poete "Je crois qu’il ne reste que nous 2."

    player "Oui. Mais je vais aller voir comment vont les autres."

    poete "Tu veux vraiment pas rester avec moi ?"

    player "Non merci."

    $pensée = True 

    hide Arthur

    player "Je m’éloigne et me retrouve seul"

    jump choix_soirée

label poete_no_cute :

    enf "Pfff, je m’en vais moi."

    poete "Je te suis"

    $pensée = True 
    
    hide Arthur
    hide Jimmy

    player "Je me retrouve seul."

    jump choix_soirée



label zero_verre :

    player "Je vais bien ne t’inquiète pas, je suis encore lucide contrairement à certain."

    enf "Bien joué [nom]. Tu remontes un peu dans mon estime."

    player "Tu m’en vois flatté."

    enf "Ne sois pas trop confiant. "
    
    menu :
        poete "[nom], tu n’aurais pas envie qu’on s’isole un peu… rien que tous les deux ? Je dis ça pour qu’on fasse connaissance évidemment."

        "oui" :
            jump charme_poete

        "non":
            jump no_charme_poete


label charme_poete :

    enf """Non mais ça va pas la tête !?

    Viens Arthur, tu dis n’importe quoi en étant saoul.
    
    Et toi [nom], tu me déçois. Tu profites de la faiblesse des autres."""

    hide Arthur
    hide Jimmy

    $pensée = True

    player "Je me retrouve seul."

    jump choix_soirée

label no_charme_poete :

    enf """Oula, tu commences vraiment à perdre la tête mon pauvre Arthur.
    
    Je vais m’occuper de lui.
    
    On te laisse [nom]."""

    hide Arthur
    hide Jimmy

    $pensée = True

    player "Je me retrouve seul."

    jump choix_soirée


label choix_soirée :

    player """J’observe autour de moi et repère les groupes qui se sont formés.

    D’un côté, Jimmy a raccompagné Arthur auprès de Philippe. Sylas se tient derrière, et a l’air de les observer à l’écart silencieusement.

    De l’autre, Gustav parle fort, une pinte à la main. Il a un grand sourire et les joues roses. Manifestement, il n’a pas lésiné sur la boisson et ne semble pas s’en plaindre.
    
    Enfin, Aaron, le capitaine de nouveau venu, est bien plus calme que tantôt et se trouve avec des membres de son équipage Avec son second, ils observent chaque personne présente, peut être dans l’espoir de faire un sale coup."""

    menu :
        "Rejoindre Sylas" :
            $love_S += 2
            jump soirée_Sylas

        "Rejoindre Gustav" :
            $love_G += 2
            jump soirée_Gustav

        "Rejoindre Aaron" :
            $love_A += 2
            jump soirée_Aaron


