import random
import string

class CaptchaGenerator:
    def __init__(self, length=6):
        self.length = length
        self.captcha = self.generate_captcha()

    def generate_captcha(self):
        captcha = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(self.length))
        return captcha

    def get_captcha(self):
        return self.captcha

    def check_captcha(self, user_input):
        return self.captcha == user_input

class CaptchaImageGenerator:
    def __init__(self, captcha, width=200, height=100):
        self.captcha = captcha
        self.width = width
        self.height = height

    def generate_image(self):
        from PIL import Image, ImageDraw, ImageFont
        img = Image.new('RGB', (self.width, self.height), color = (73, 109, 137))
        d = ImageDraw.Draw(img)
        fnt = ImageFont.load_default()
        d.text((10,10), self.captcha, font=fnt, fill=(255, 255, 0))
        img.save('captcha.png')

def main():
    captcha_generator = CaptchaGenerator()
    captcha = captcha_generator.get_captcha()
    print(captcha)
    captcha_image_generator = CaptchaImageGenerator(captcha)
    captcha_image_generator.generate_image()

    while True:
        user_input = input("Enter the captcha: ")
        if captcha_generator.check_captcha(user_input):
            print("Captcha is correct")
            break
        else:
            print("Captcha is incorrect")

if __name__ == "__main__":
    main()