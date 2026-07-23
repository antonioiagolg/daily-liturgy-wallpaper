import httpx
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont

WIDTH  = 2560
HEIGHT = 1440

def multiline_text(text):
    splitted = text.split()
    count = 0
    max = 25
    result = ""
    for word in splitted:
        count += 1
        if count == max:
            result += f"{word}\n"
            count = 0
        else:
            result += f"{word} "
    return result



with Image.new(mode="RGBA", size=(WIDTH, HEIGHT), color=(5,5,5)) as img:
    response = httpx.get("https://liturgia.cancaonova.com/pb/")
    soup = BeautifulSoup(response.text)

    first_lecture = soup.find_all(id="liturgia-1")[0].text
    salm = soup.find_all(id="liturgia-2")[0].text
    gospel = soup.find_all(id="liturgia-4")[0].text

    draw = ImageDraw.Draw(img)
    txt = ImageFont.truetype("/usr/share/fonts/TTF/Iosevka-Regular.ttc", 25)

    draw.multiline_text((200,50),  multiline_text(first_lecture), font=txt, fill=(255,254,253), align="center")
    draw.multiline_text((200,460), multiline_text(salm),          font=txt, fill=(255,254,253), align="center")
    draw.multiline_text((200,860), multiline_text(gospel),        font=txt, fill=(255,254,253), align="center")
    img.show()

