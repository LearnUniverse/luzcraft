# ============================================================
# TUNEL HONEY RUSH - Minecraft Education Edition
# ============================================================
# POPIS:
#   Minihra s tunelovou dráhou relativní k pozici kamery
#   (pos_camera). Hráč prochází dlouhým tunelem (75 bloků),
#   ve kterém jsou náhodně rozmístěné pavučiny (zpomalení) a
#   medové bloky (zpomalení/lepkavost). Na konci dráhy je
#   zlatá plošina jako cíl.
#
# HLAVNÍ MECHANIKY:
#   - on_chat("22")      -> vytvoří malou testovací plošinu
#                          (STONE_BRICKS) před kamerou
#   - on_chat("start")   -> vygeneruje celou dráhu: podlahu a
#                          boční stěny tunelu, zlatou cílovou
#                          plošinu, 50 náhodně umístěných
#                          pavučin a 50 medových bloků jako
#                          překážky, a vyčistí startovní bod
#
# KLÍČOVÉ PROMĚNNÉ:
#   pos_camera(x, y, z)  - souřadnice relativní k pohledu/pozici
#                          kamery hráče, používané pro
#                          generování všech prvků dráhy
# ============================================================

def on_on_chat():
    blocks.fill(STONE_BRICKS,
        pos_camera(2, -1, 10),
        pos_camera(-2, -1, 0),
        FillOperation.REPLACE)
player.on_chat("22", on_on_chat)

def on_on_chat2():
    blocks.fill(STONE_BRICKS,
        pos_camera(7, -1, 1),
        pos_camera(-7, -1, 80),
        FillOperation.REPLACE)
    blocks.fill(STONE_BRICKS,
        pos_camera(7, 1, 80),
        pos_camera(7, 0, 1),
        FillOperation.REPLACE)
    blocks.fill(STONE_BRICKS,
        pos_camera(-7, 1, 80),
        pos_camera(-7, 0, 1),
        FillOperation.REPLACE)
    blocks.fill(GOLD_BLOCK,
        pos_camera(-7, -1, -10),
        pos_camera(7, -1, -25),
        FillOperation.REPLACE)
    for index in range(50):
        blocks.place(COBWEB,
            pos_camera(randint(-6, 6), randint(0, 2), randint(5, 75)))
    for index2 in range(50):
        blocks.place(HONEY_BLOCK,
            pos_camera(randint(-6, 6), randint(0, 2), randint(5, 75)))
    blocks.fill(GRASS,
        pos_camera(0, 0, 0),
        pos_camera(0, 0, 0),
        FillOperation.REPLACE)
player.on_chat("11", on_on_chat2)

def on_travelled_swim_lava():
    pass
player.on_travelled(SWIM_LAVA, on_travelled_swim_lava)
