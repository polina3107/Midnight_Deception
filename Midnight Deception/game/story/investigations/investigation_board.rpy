label investigation_board:

    scene board with fade

    if not seen_board_hint:
        $ seen_board_hint = True
        call screen hint_card(
            "Розстав докази",
            "Перетягуй кожен знайдений доказ до того, на кого, на твою думку, він вказує. Коли докази будуть складені правильно, ти зможеш назвати винного."
        )

    call screen investigation_board

    jump investigation


init python:

    BOARD_SLOTS = [
        (310, 800), (530, 800), (750, 800), (970, 800), (1190, 800), (1410, 800),
        (90, 920), (310, 920), (530, 920), (1190, 920), (1410, 920), (1630, 920),
    ]

    def save_board_positions(drags, drop):

        for drag in drags:
            investigation_board_positions[drag.drag_name] = (drag.x, drag.y)

        killer = check_board_solution()

        if killer:
            renpy.call_in_new_context("endings", killer)

    def evidence_in_zone(zone):
        x1, y1, x2, y2 = zone
        found = set()
        for name, pos in investigation_board_positions.items():
            cx = pos[0] + 100
            cy = pos[1] + 55
            if x1 <= cx <= x2 and y1 <= cy <= y2:
                found.add(name)
        return found

    def check_board_solution():

        zones = {
            "enn": (193, 297, 464, 703),
            "sophie": (596, 298, 932, 703),
            "victor": (990, 295, 1391, 703),
            "miles": (1392, 296, 1871, 703)
        }

        required_evidence = {
            "enn": [
                "amulet",
                "scarf",
                "victor-words-enn"
            ],

            "sophie": [
                "letter",
                "kettle",
                "sophie-words-sophie"
            ],

            "victor": [
                "knife",
                "blood",
                "sophie-words-victor"
            ],

            "miles": [
                "lighter",
                "miles-words"
            ]
        }

        for character, evidence_list in required_evidence.items():

            if evidence_in_zone(zones[character]) == set(evidence_list):
                return character

        return None


screen investigation_board():

    add "images/bg/board.png"

    if investigation_inventory:

        draggroup:

            for i, evidence in enumerate(investigation_inventory):

                $ drag_id = evidence

                $ evidence_data = investigation_evidence_data[evidence]
                $ evidence_image = evidence_data["image"]
                $ evidence_text = evidence_data["text"]

                if drag_id in investigation_board_positions:

                    $ evidence_x = investigation_board_positions[drag_id][0]
                    $ evidence_y = investigation_board_positions[drag_id][1]

                else:

                    $ free_slot = 0

                    for other_evidence in investigation_inventory:

                        if other_evidence == evidence:
                            break

                        if other_evidence in investigation_board_positions:
                            continue

                        $ free_slot += 1

                    $ slot_pos = BOARD_SLOTS[free_slot % len(BOARD_SLOTS)]
                    $ evidence_x = slot_pos[0]
                    $ evidence_y = slot_pos[1]


                drag:
                    drag_name drag_id
                    xpos evidence_x
                    ypos evidence_y
                    draggable True
                    dragged save_board_positions

                    frame:
                        xsize 200
                        ysize 110
                        background "#101820ee"

                        if evidence_image:

                            add evidence_image:
                                xalign 0.5
                                ypos 5
                                xysize (80, 65)

                            text evidence_text:
                                xalign 0.5
                                ypos 73
                                xmaximum 185
                                text_align 0.5
                                size 17

                        else:

                            text evidence_text:
                                xalign 0.5
                                yalign 0.5
                                xmaximum 180
                                text_align 0.5
                                size 17


    else:

        text "У вас поки немає доказів":
            xalign 0.5
            ypos 850
            size 24
            color "#aaa"


    textbutton "Повернутися" style "explore_back_button":
        action Jump("investigation")