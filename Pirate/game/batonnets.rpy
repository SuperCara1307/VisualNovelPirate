# Jeu des bâtonnets contre l'ordinateur, avec sa propre interface
# Chacun prend 1, 2 ou 3 bâtonnets. Celui qui prend le dernier a perdu.
# Appel : call jeu_batonnets(0.3)   (0.0 = facile, 1.0 = expert)

default batons = 20
default prise = 0
default message_batonnets = ""


screen batonnets_ecran(fini=False):
    modal True

    # fond de l'interface
    add Solid("#1b2a3a")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 40

        text "Jeu des bâtonnets" size 60 xalign 0.5
        text "Celui qui prend le dernier a perdu." size 28 xalign 0.5
        text "[message_batonnets]" xalign 0.5

        hbox:
            xalign 0.5
            spacing 14
            ysize 220
            for i in range(batons):
                add Solid("#d9a066", xsize=14, ysize=220)

        text "Bâtonnets restants : [batons]" xalign 0.5

        hbox:
            xalign 0.5
            spacing 60
            if fini:
                textbutton "Continuer" action Return(True)
            else:
                for n in range(1, 4):
                    textbutton "Prendre [n]":
                        action Return(n)
                        sensitive n <= batons


label jeu_batonnets(niveau_ordi=0.7, adversaire="l'ordinateur"):
    $ batons = 20
    $ message_batonnets = "À toi de commencer."
    window hide
    jump tour_batonnets


label tour_batonnets:
    call screen batonnets_ecran
    $ prise = _return
    $ batons -= prise

    if batons == 0:
        $ message_batonnets = "Tu as pris le dernier bâtonnet. Perdu !"
        call screen batonnets_ecran(fini=True)
        return False

    # Tour de l'[adversaire]
    python:
        prise_joueur = prise
        prise = (batons - 1) % 4
        if prise == 0 or (batons > 4 and renpy.random.random() > niveau_ordi):
            prise = renpy.random.randint(1, min(3, batons))
        batons -= prise
        message_batonnets = "Tu en as pris %d, %s en a pris %d." % (prise_joueur, adversaire, prise)

    if batons == 0:
        $ message_batonnets = "%s a pris le dernier bâtonnet. Gagné !" % adversaire
        call screen batonnets_ecran(fini=True)
        return True

    # empêche de revenir en arrière pour changer son coup
    $ renpy.block_rollback()
    jump tour_batonnets
