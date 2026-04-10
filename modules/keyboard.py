import cv2

# Keyboard layout
keys = [
    ["Q","W","E","R","T","Y","U","I","O","P"],
    ["A","S","D","F","G","H","J","K","L","_SPACE_"],
    ["Z","X","C","V","B","N","M",".","<-","OK"]
    
]

# Draw keyboard
def draw_keyboard(frame, selected_key=None):
    h, w, _ = frame.shape

    key_width = w // 10
    key_height = h // 6

    for i, row in enumerate(keys):
        for j, key in enumerate(row):

            # 👉 Special case for SPACE (bigger width)
            if key == "SPACE":
                x = j * key_width
                y = i * key_height + (h // 2)

                space_width = key_width * 2  # 🔥 double size

                if selected_key == key:
                    color = (0, 255, 0)
                else:
                    color = (255, 255, 255)

                cv2.rectangle(frame, (x, y),
                              (x + space_width, y + key_height),
                              color, 2)

                cv2.putText(frame, "SPACE", (x + 20, y + 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

            else:
                x = j * key_width
                y = i * key_height + (h // 2)

                if selected_key == key:
                    color = (0, 255, 0)
                else:
                    color = (255, 255, 255)

                cv2.rectangle(frame, (x, y),
                              (x + key_width, y + key_height),
                              color, 2)

                cv2.putText(frame, key, (x + 20, y + 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)