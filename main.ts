let choice = 0
input.onGesture(Gesture.Shake, function on_gesture_shake() {
    let choice = randint(0, 2)
    if (choice == 0) {
        basic.showIcon(IconNames.SmallSquare)
        basic.pause(1000)
        basic.clearScreen()
    } else if (choice == 1) {
        basic.showIcon(IconNames.Diamond)
        basic.pause(1000)
        basic.clearScreen()
    } else if (choice == 2) {
        basic.showIcon(IconNames.Scissors)
        basic.pause(1000)
        basic.clearScreen()
    }
    
})
