import cv2

# Keyboard layout
keys = [
    ["Q","W","E","R","T","Y","U","I","O","P"],
    ["A","S","D","F","G","H","J","K","L","_"],
    ["Z","X","C","V","B","N","M",".","<-","OK"]
]

# Draw keyboard
def draw_keyboard(frame, selected_key=None):
    h, w, _ = frame.shape

    key_width = w // 10
    key_height = h // 6
    
    selected_row = 0
    selected_col = 0
    text = ""

    for i, row in enumerate(keys):
        for j, key in enumerate(row):
            x = j * key_width
            y = i * key_height + (h // 2)

            # Highlight selected key
            if selected_key == key:
                color = (0, 255, 0)
            else:
                color = (255, 255, 255)

            cv2.rectangle(frame, (x, y), 
                          (x + key_width, y + key_height), 
                          color, 2)

            cv2.putText(frame, key, (x + 20, y + 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)