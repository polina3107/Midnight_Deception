init:
    transform left2:
        xalign 0.3
        yalign 1.0
        anchor (0.5, 1.0)

    transform right2:
        xalign 0.7
        yalign 1.0
        anchor (0.5, 1.0)

    transform left3:
        xalign 0.25
        yalign 1.0
        anchor (0.5, 1.0)

    transform right3:
        xalign 0.75
        yalign 1.0
        anchor (0.5, 1.0)

    transform left4:
        xalign 0.1
        yalign 1.0
        anchor (0.5, 1.0)

    transform right4:
        xalign 0.9
        yalign 1.0
        anchor (0.5, 1.0)

    transform screen_shake:
        subpixel True
        parallel:
            linear 0.05 xoffset -5 yoffset 3
            linear 0.05 xoffset 4 yoffset -4
            linear 0.05 xoffset -3 yoffset 2
            linear 0.05 xoffset 2 yoffset -3
            repeat

    transform hit_flash:
        alpha 0.0
        zoom 1.5

        linear 0.08 alpha 1.0 zoom 1.0
        linear 0.25 alpha 0.0


    transform key_pop:
        alpha 0.0
        zoom 1.5

        linear 0.08 alpha 1.0 zoom 1.0
        linear 0.12 zoom 1.1
        linear 0.12 zoom 1.0

transform sophie_size:
    zoom 0.6

transform ann_size:
    zoom 0.63

transform victor_size:
    zoom 0.65

transform side_size:
    zoom 0.6
