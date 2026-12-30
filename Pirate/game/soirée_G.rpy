
label soirée_Gustav :

    show Gustav

    $pensée = True

    player "Je me rapproche de l’emplacement du Capitaine. Il est le centre de l’attention durant cette soirée."

    capG """Amusez vous mes amis, je veux voir tout le monde qui profite de cette soirée.

    [nom] ! Comment tu trouve cette fête ? Grandiose n'est ce pas ?"""

    menu :
        "Oui, c’est vraiment super !" :
            capG "Ravi de l'entendre ! J'éspère que tu apprécieras tout autant nos fêtes de la mouette."

            player "Vos quoi ?"

            capG "Je te fais marché. Les fêtes à thème, très peu pour moi."

        "Je ne sais pas où me mettre." :
            capG "Ne t'en fais pas, tu peux rester avec moi, je vais te montrer à quoi ressemble une vraie fête de pirate."

            player "Il me tend sa chope de bière."

            capG "Prend une gorgée, ça te mettra dans l'ambiance."

            menu :
                "Accepter" :
                    player "Je prends la chope et bois une gorgée."

                "Refuser" :
                    $pensée = False

                    player "Ca ira merci."


    capG "L’équipage de Aaron ne t’as pas fait de misère ?"

    $pensée = False

    player """Il ne sont pas revenu me voir après votre intervention.
    
    Vous avez l’air de bien vous porter aussi."""

    capG "Evidemment que je vais bien. Quand mon équipage est heureux, je suis heureux."

    $choixA = False
    $choixB = False
    $choixC = False
    $fin_gus = False

    jump discussion_G

label discussion_G :

    menu :
        capG "Dit moi [nom], qu’est ce que tu viens faire dans le coin ?"

        "Prendre des nouvelles" if not choixA :
            $choixA = True
            jump nouvelles

        "Le remercier de s’être interposé face à Aaron" if not choixB :
            $choixB = True
            jump merci_defense

        "Poser des question sur Aaron" if not choixC :
            $choixC = True
            jump FAQ_Aaron

        "Aller se coucher" :
            $love_G -= 2
            $fin_gus = True
            jump fin_gus


label fin_gus :
    
    $pensée = False

    player "Je suis fatigué, je vais vous laisser."

    capG "Dommage, passe une bonne nuit."

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter


label nouvelles :

    $pensée = False

    player "Je voulais savoir comment ça allait après cette rencontre pour le moins mouvementée."

    capG "Je me porte à merveille. C’est gentil de t'inquiéter."

    menu :
        capG "Tu veux un verre ?"
        "Accepter" :
            jump suite_nouvelles
        "Ne pas boire" :
            jump suite_nouvelles

label suite_nouvelles :

    $pensée = True

    player "Malgré tous les verres qu’il a bu de son côté, il semble encore maître de lui-même."

    $pensée = False

    player "Vous tenez drôlement bien l’alcool Capitaine."

    capG """C’est un don pour lequel je suis fière je l’avoue. Même si ça n’a pas aucun effet sur moi.

    Par exemple, j’ai l’impression de voir un énorme rat sur le pont, mais je crois bien que ce n’est qu’Aaron. """

    $pensée = True 

    player "Nous rions, puis son regard se pose sur moi et un flottement s’installe."

    $pensée = False

    player "Tout va bien ?"

    capG """Oui, je crois que j’ai juste eu une nouvelle hallucination.

    Tu avais d’autres choses dont tu voulais me faire part ?"""

    if choixA and choixB and choixC :
        jump fin_discussion_gus

    else :
        jump discussion_G

label merci_defense :

    $pensée = False

    player "Merci de m’avoir soutenu tout à l’heure face à l’autre Capitaine et son bras droit."

    capG "Aaron et Ingrid ? Il ne faut pas hésiter à leur tenir tête. Ils semblent agressifs comme ça, mais en réalité ils ne feraient pas mal à une mouche."

    player "C’est surtout que vous avez agit comme si j’étais un membre de l’équipage et je n’en attendais pas autant."

    capG "Comment ça ? Bien sûr que tu fais partie de l’équipage. Tu n’es pas juste un sous-fifre qui doit nous mener à un trésor."

    capG "{size=*0.7}Même si c’est un plus.{/size}"

    menu :
        capG "Et puis avoue, je suis sur que tu m’adores. Tu as peut-être même le béguin pour moi."

        "Nier" :
            jump deni_gus

        "Avouer l'apprécier" :
            $love_G += 1
            jump notbad_gus
    
label deni_gus :
    #C'est drole c'est cool
    player "Finalement vous avez sûrement un peu trop bu."

    capG """Tu nies, mais mon flaire ne me trompe jamais. J’ai comme un sixième sens pour ces choses-là.

    Mais ne t’inquiète pas, le jour où tu avoueras, je prendrais le temps de considérer la question."""

    player "C’est vraiment trop gentil à vous."

    if choixA and choixB and choixC :
        jump fin_discussion_gus

    else :
        jump discussion_G


label notbad_gus :
    #On comprend ou on va mais azy chelou
    player "Je dois dire que vous n’êtes plus aussi impressionnant que lors de notre première rencontre."

    capG "Va jusqu’au bout de ta pensée."

    player "Vous êtes peut-être plus finalement qu’un simple capitaine pirate tyrannique."

    capG "Tyrannique ? Tu avais vraiment cette vision d’un pirate ?"

    player "Je dois dire que je n’en avais jamais rencontré auparavant."

    capG "Content d’avoir pu changer ta vision des pirates."

    if choixA and choixB and choixC :
        jump fin_discussion_gus

    else :
        jump discussion_G


label FAQ_Aaron :

    $pensée = False

    player "Avec l’autre Capitaine, vous avez l’air proche, mais en même temps vous êtes en désaccord."

    capG "On a nos différents avec Aaron, chacun a sa vision du monde, mais on ne se déteste pas pour autant."

    player "Sylas m’avait parlé d’un événement qui a fracturé votre relation à tous les deux. Qu’est-ce que c’était ? "

    if love_G >= 3 :
        capG """Après avoir trouvé un trésor avec notre ancien équipage, nous n’étions pas d’accord sur la façon de l’utiliser.
        
        Tout le monde était mal en point et nous manquions de vivres. Je voulais donc profiter de cet amoncellement d’or pour refaire le plein et prendre soin de tout le monde.
        
        Mais Aaron n’était pas de cet avis. Il s’est enfui avec une grande partie du trésor, ne nous laissant que de quoi survivre.
        
        Il est resté introuvable pendant près d’une semaine. Quand nous l’avons retrouvé, c’était les mains dans les poches et sans aucune pièce d’or. Il nous avait abandonnés, et ça c’était impardonnable, mais je me suis rendu compte plus tard que la situation était plus compliquée que ce que je pensais."""

        player "Qu’est ce qu’il a fait ? Il a caché le trésor ?"

        capG "Non, il a tout donné."

        player"Donné ?"

        capG "Il ne nous a jamais dit à qui. Certains pensent qu’il a des relations influentes, d’autres qu’il a fait un don à des personnes dans le besoin."

        player "Et quelle est la vraie version ?"

        capG "A l’époque je retenais seulement qu’il nous avait abandonné, et aujourd’hui je ne veux pas savoir."


    else :
        capG "Ne gâche pas la fête s’il te plait. Je ne veux pas parler de cette histoire."

    if choixA and choixB and choixC :
        jump fin_discussion_gus

    else :
        jump discussion_G

label fin_discussion_gus :

    capG "Merci d’être venu me parler [nom], c’était très agréable."

    player "J’espère qu’on pourra remettre ça."

    capG """Tu vois tu ne peux pas te passer de moi.

    HEY LES GARS ! JE CROIS QU’IL A LE BÉGUIN POUR MOI."""

    player "Mais ça ne va pas de crier comme ça !?"

    capG """J’ai un sixième sens, ne l’oublie pas.

    [nom] tu n’as pas intérêt à aller voir ailleurs. Tu fais partie de la famille de l’équipage, alors ne nous abandonne pas s’il te plait."""

    menu :
        "Finir le chapitre 2" :
            $chapitre3 = True
            call screen select_chapter






