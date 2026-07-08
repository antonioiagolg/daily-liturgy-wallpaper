import httpx
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont

def multiline_text(text):
    splitted = text.split()
    count = 0
    max = 15
    result = ""
    for word in splitted:
        count += 1
        if count == max:
            result += f"\n{word}"
            count = 0
        else:
            result += f" {word}"
    return result



with Image.new(mode="RGBA", size=(2560, 1440), color=(5,5,5)) as img:
    response = httpx.get("https://liturgia.cancaonova.com/pb/")
    soup = BeautifulSoup(response.text)
    first_lecture = soup.find_all(id="liturgia-1")[0].text

    draw = ImageDraw.Draw(img)
    txt = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Bold.ttf",20)
    draw.multiline_text((10,10), multiline_text(first_lecture), font=txt, fill=(255,254,253))

    img.show()

