from pynput.mouse import Listener

def write_to_file(x,y):
    print('position of current mouse {0}'.format((x,y)) )


with Listener(on_move=write_to_file) as l:
    l.join()