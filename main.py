import tkinter
import random

POPUP_CNT=1000
GENERATE_INTERVAL=60 # 60ms生成一个弹窗
POPUP_TIME_MIN=3000
POPUP_TIME_MAX=6000
WIDTH_MIN=180
WIDTH_MAX=220
HEIGHT_MIN=40
HEIGHT_MAX=60

messages = [
    '我喜欢你', '♥', '喜欢你', 'love you',
    '想你了', '♥♥♥', '永远爱你', '你最可爱',
    '心动瞬间', '满屏爱意', '♥心动', '超喜欢你',
    '你是我的唯一', '我爱你', '♥永恒', '我想和你在一起',
    '遇见你真好', '♥心之所向', '每天想你', '你最特别',
    '一生有你', '♥甜甜蜜蜜', '喜欢你的一切', '只喜欢你',
    '心跳加速', '♥浪漫时光', '我愿意', '有你真好',
    '满眼都是你', '♥不离不弃', '深情不及久伴', '爱你到永远',
    '你偷走了我的心', '♥命中注定', '思念成海', '执子之手',
    '与子偕老', '♥岁月静好', '心只为你动', '专属告白',
    'love u forever', '♥一心一意', '爱的告白', '非你不可'
]

colors = [
    '#F8C8DC',
    '#F5A9CB',
    '#E9967A',
    '#F0E68C',
    '#98FB98',
    '#87CEEB',
    '#DDA0DD',
    '#FFDAB9',
    '#B0E0E6',
    '#D8BFD8',
    '#FFE4B5',
    '#E6E6FA',
    '#FFEBCD',
    '#F5DEB3',
    '#98D8C8',
    '#F9CB9C',
    '#C9A0DC',
    '#B5EAD7',
    '#C7CEEA',
    '#FCE1E4'
]

all_popups=[]

def create_popup(main_root,main_popup_counter):
    msg = random.choice(messages)
    color = random.choice(colors)
    font_size = random.randint(12,16)

    popup=tkinter.Toplevel(main_root)
    popup.bind('<Escape>', on_esc_press)
    popup.focus_set()

    all_popups.append(popup)

    popup.title("I LOVE YOU")
    popup.configure(background=color)

    width = random.randint(WIDTH_MIN, WIDTH_MAX)
    height = random.randint(HEIGHT_MIN, HEIGHT_MAX)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x = random.randint(50, screen_width - width - 50)
    y = random.randint(50, screen_height - height - 50)

    popup.geometry("%dx%d+%d+%d" % (width, height, x, y))

    label = tkinter.Label(
        popup,
        text=msg,
        background=color,
        fg="#FF0000" if "♥" in msg else "#000000",
        font=("Microsoft YaHei",font_size)
    )
    label.pack(expand=True,fill="both")

    def destroy_popup():
        if popup in all_popups:
            all_popups.remove(popup)
        popup.destroy()
        main_popup_counter[0] -= 1

    popup.after(random.randint(POPUP_TIME_MIN, POPUP_TIME_MAX), destroy_popup) # noqa: PylintArgsCheck
    main_popup_counter[0] += 1


def on_esc_press(_=None):
    for popup in all_popups[:]:
        try:
            popup.destroy()
        except tkinter.TclError:
            pass
    root.quit()
    root.destroy()

if __name__ == '__main__':
    root = tkinter.Tk()
    root.withdraw()

    root.bind('<Escape>', on_esc_press)
    root.focus_set()

    popup_counter = [0]

    for i in range(POPUP_CNT):
        root.after(i * GENERATE_INTERVAL, create_popup,root,popup_counter)

    root.mainloop()