# 언어 이름표 "한국어" 그림 (원본 "中文（简体）" 이름표와 같은 색·높이)
#   설정 화면·언어 선택 화면: 파랑(70,131,174), 원래 레이어 크기에 맞춰 오른쪽을 투명으로 채움
#   언어 팝업: 보통(nm) 파랑, 마우스 올림(ov) 흰색
import os
from PIL import Image, ImageDraw, ImageFont
FONT = 'C:/Windows/Fonts/malgunbd.ttf'
BLUE = (70, 131, 174); WHITE = (255, 255, 255)
def label(h, color, size, width=None):
    f = ImageFont.truetype(FONT, size)
    l, t, r, b = f.getbbox('한국어')
    w = width or (r - l + 2)
    im = Image.new('RGBA', (w, h), color + (0,))
    ImageDraw.Draw(im).text((1 - l, (h - (b - t)) // 2 - t), '한국어', font=f, fill=color + (255,))
    return im
if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images')
    os.makedirs(out, exist_ok=True)
    label(24, BLUE, 22, 126).save(os.path.join(out, 'label_conf_ko.png'))
    label(22, BLUE, 21, 117).save(os.path.join(out, 'label_ls_ko.png'))
    label(22, BLUE, 21).save(os.path.join(out, 'popup_nm_ko.png'))
    label(22, WHITE, 21).save(os.path.join(out, 'popup_ov_ko.png'))
    print(Image.open(os.path.join(out, 'popup_nm_ko.png')).size)
