label investigation_board:

    call screen investigation_board

    jump investigation


init python:

    def save_board_positions(drags, drop):

        for drag in drags:
            investigation_board_positions[drag.drag_name] = (drag.x, drag.y)

        killer = check_board_solution()

        if killer:
            renpy.call_in_new_context("endings", killer)


    def check_board_solution():

        zones = {
            "enn": (193, 297, 464, 703),
            "sophie": (596, 298, 932, 703),
            "victor": (990, 295, 1391, 703),
            "miles": (1390, 296, 1871, 903)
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

            x1, y1, x2, y2 = zones[character]

            all_correct = True

            for evidence in evidence_list:

                if evidence not in investigation_board_positions:
                    all_correct = False
                    break

                evidence_x = investigation_board_positions[evidence][0]
                evidence_y = investigation_board_positions[evidence][1]

                center_x = evidence_x + 100
                center_y = evidence_y + 55

                if not (
                    x1 <= center_x <= x2
                    and
                    y1 <= center_y <= y2
                ):
                    all_correct = False
                    break

            if all_correct:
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

                    $ col = free_slot % 6
                    $ row = free_slot // 6

                    $ evidence_x = 330 + col * 220
                    $ evidence_y = 815 + row * 125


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


    textbutton "Повернутися":
        xpos 80
        ypos 40
        action Jump("investigation")