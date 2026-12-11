default can_skip = True

default ch_phlegmatic = 0
default ch_choleric = 0

default investigation_inventory = []
default investigation_board_positions = {}
default investigation_evidence_data = {

    "amulet": {
        "text": "Амулет",
        "image": "images/investigation/board/amulet.png"
    },

    "scarf": {
        "text": "Шарф",
        "image": "images/investigation/board/scarf.png"
    },

    "victor-words-enn": {
        "text": "Енн згадала, що Віктор бачив дивну фігуру біля будинку.",
        "image": None
    },

    "letter": {
        "text": "Лист Софі",
        "image": "images/investigation/board/letter.png"
    },

    "kettle": {
        "text": "Чайник",
        "image": "images/investigation/board/kettle.png"
    },

    "sophie-words-sophie": {
        "text": "Софі розповіла про події того вечора.",
        "image": None
    },

    "knife": {
        "text": "Ніж",
        "image": "images/investigation/board/knife.png"
    },

    "blood": {
        "text": "Сліди крові",
        "image": "images/investigation/board/blood.png"
    },

    "sophie-words-victor": {
        "text": "Віктор розповів свою версію подій.",
        "image": None
    },

    "lighter": {
        "text": "Запальничка",
        "image": "images/investigation/board/lighter.png"
    },

    "miles-words": {
        "text": "Майлз розповів свою версію подій.",
        "image": None
    }
}

default ann_words_ann = False
default ann_words_sophie = False
default miles_words_sophie = False
default sophie_words_victor = False

default ann_evidence = []
default sophie_evidence = []
default victor_evidence = []
default miles_evidence = []

init python: 
    g = Gallery()

    g.locked_button = "images/bg/gallery/locked.png"

    g.button("ending1")
    g.condition("persistent.ending1")
    g.image("images/bg/police.png")

    g.button("ending2")
    g.condition("persistent.ending2")
    g.image("images/bg/daniel_office.png")

    g.button("ending3")
    g.condition("persistent.ending3")
    g.image("images/bg/kitchen.png")

    g.button("ending4")
    g.condition("persistent.ending4")
    g.image("images/bg/balcony.png")

    g.button("ending5")
    g.condition("persistent.ending5")
    g.image("images/bg/living_room.png")

    g.button("ending6")
    g.condition("persistent.ending6")
    g.image("images/bg/guest_room.png")