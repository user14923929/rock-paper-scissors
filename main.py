choice = 0

def on_gesture_shake():
    choice = randint(0, 2)
    if choice == 0:
        basic.show_icon(IconNames.SMALL_SQUARE)
        basic.pause(1000)
        basic.clear_screen()
    elif choice == 1:
        basic.show_icon(IconNames.DIAMOND)
        basic.pause(1000)
        basic.clear_screen()
    elif choice == 2:
        basic.show_icon(IconNames.SCISSORS)
        basic.pause(1000)
        basic.clear_screen()
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
