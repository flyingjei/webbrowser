import webbrowser
import random
import os
import sys
import time

print("==============================webbrowser platform===============================")
user_code = random.rendint(100000, 1000000)
print("user code:", user_code)
language_setting = input("What language do you speak? (ex: korean):")

def korean():
    while True:
       user_input = input("(/help를 입력하면 사용가능한 명령어 목록을 볼 수 있습니다.)>>>")
       
       if user_input == "/help":
           print("*********사용 가능한 명령어 목록*********")
           print("/open.ygames - 얀댁스 게임즈를 엽니다.")
           print("/open.cgames - 크레이지 게임즈를 엽니다.")
           print("/open.poki - 포키를 엽니다.")
           print("/open.minecraft - 마인크래프트를 엽니다.")
           print("/open.youtube - 유튜브를 엽니다.")
           print("/open.naver - 네이버를 엽니다.")
           print("/open.google - 구글 브라우저를 엽니다.")
           print("* 위 명령어 중 없는 사이트는 'https://' 를 치고 원하는 사이트를 치세요. *")
       
       elif user_input == "/open.ygames":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성능에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "open.youtube":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("잠시 가다려 주세요... 사이트를 여는 중입니다.")
           print("프로그렘을 실행하는 컴퓨터의 성는에 따라 몇 초 지연될 수 있습니다.")
           webbrowser.open(user_input)

def english():
    while True:
       user_input = input("(/help to see the list of available commands.)>>>")
       
       if user_input == "/help":
           print("*********List of Available Commands*********")
           print("/open.ygames - Opens Yandex Games.")
           print("/open.cgames - Opens Crazy Games.")
           print("/open.poki - Opens Poki.")
           print("/open.minecraft - Opens Minecraft.")
           print("/open.youtube - Opens YouTube.")
           print("/open.naver - Opens Naver.")
           print("/open.google - Opens Google browser.")
           print("* For sites not listed above, type 'https://' followed by the site you want to visit. *")
       
       elif user_input == "/open.ygames":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("Please wait... Opening the site.")
           print("Depending on your computer's performance, there may be a few seconds delay.")
           webbrowser.open(user_input)

def chinese():
    while True:
       user_input = input("（输入/help可查看可用命令列表。）>>>")
       
       if user_input == "/help":
           print("*********可用命令列表*********")
           print("/open.ygames - 打开Yandex游戏。")
           print("/open.cgames - 打开Crazy Games。")
           print("/open.poki - 打开Poki。")
           print("/open.minecraft - 打开Minecraft。")
           print("/open.youtube - 打开YouTube。")
           print("/open.naver - 打开Naver。")
           print("/open.google - 打开Google浏览器。")
           print("* 如果没有你想要的网站，请输入'https://'加上你想访问的网站。*")
       
       elif user_input == "/open.ygames":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("请稍等...正在打开网站。")
           print("根据你电脑的性能，可能会有几秒钟的延迟。")
           webbrowser.open(user_input)

def norwegian():
    while True:
       user_input = input("(/help for å se listen over tilgjengelige kommandoer.)>>>")
       
       if user_input == "/help":
           print("*********Liste over tilgjengelige kommandoer*********")
           print("/open.ygames - Åpner Yandex Games.")
           print("/open.cgames - Åpner Crazy Games.")
           print("/open.poki - Åpner Poki.")
           print("/open.minecraft - Åpner Minecraft.")
           print("/open.youtube - Åpner YouTube.")
           print("/open.naver - Åpner Naver.")
           print("/open.google - Åpner Google-nettleseren.")
           print("* For nettsteder som ikke er oppført ovenfor, skriv 'https://' etterfulgt av nettstedet du vil besøke. *")
       
       elif user_input == "/open.ygames":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("Vennligst vent... Åpner nettstedet.")
           print("Avhengig av datamaskinens ytelse kan det ta noen sekunder.")
           webbrowser.open(user_input)

def japanese():
    while True:
       user_input = input("（/helpと入力すると利用可能なコマンド一覧が表示されます。）>>>")
       
       if user_input == "/help":
           print("*********利用可能なコマンド一覧*********")
           print("/open.ygames - Yandex Gamesを開きます。")
           print("/open.cgames - Crazy Gamesを開きます。")
           print("/open.poki - Pokiを開きます。")
           print("/open.minecraft - Minecraftを開きます。")
           print("/open.youtube - YouTubeを開きます。")
           print("/open.naver - Naverを開きます。")
           print("/open.google - Googleブラウザを開きます。")
           print("* 上記にないサイトは「https://」の後にアクセスしたいサイトを入力してください。*")
       
       elif user_input == "/open.ygames":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("少々お待ちください... サイトを開いています。")
           print("ご利用のパソコンの性能によっては数秒かかる場合があります。")
           webbrowser.open(user_input)

def french():
    while True:
       user_input = input("(/help pour voir la liste des commandes disponibles.)>>>")
       
       if user_input == "/help":
           print("*********Liste des commandes disponibles*********")
           print("/open.ygames - Ouvre Yandex Games.")
           print("/open.cgames - Ouvre Crazy Games.")
           print("/open.poki - Ouvre Poki.")
           print("/open.minecraft - Ouvre Minecraft.")
           print("/open.youtube - Ouvre YouTube.")
           print("/open.naver - Ouvre Naver.")
           print("/open.google - Ouvre le navigateur Google.")
           print("* Pour les sites non listés ci-dessus, tapez 'https://' suivi du site que vous souhaitez visiter. *")
       
       elif user_input == "/open.ygames":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("Veuillez patienter... Ouverture du site.")
           print("Selon les performances de votre ordinateur, cela peut prendre quelques secondes.")
           webbrowser.open(user_input)

def german():
    while True:
       user_input = input("(/help, um die Liste der verfügbaren Befehle zu sehen.)>>>")
       
       if user_input == "/help":
           print("*********Liste der verfügbaren Befehle*********")
           print("/open.ygames - Öffnet Yandex Games.")
           print("/open.cgames - Öffnet Crazy Games.")
           print("/open.poki - Öffnet Poki.")
           print("/open.minecraft - Öffnet Minecraft.")
           print("/open.youtube - Öffnet YouTube.")
           print("/open.naver - Öffnet Naver.")
           print("/open.google - Öffnet den Google-Browser.")
           print("* Für nicht aufgeführte Seiten geben Sie 'https://' gefolgt von der gewünschten Seite ein. *")
       
       elif user_input == "/open.ygames":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://yandex.com/games")
       
       elif user_input == "/open.cgames":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://crazygames.com")

       elif user_input == "/open.poki":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://poki.com")

       elif user_input == "/open.minecraft":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://classicube.net")
        
       elif user_input == "/open.youtube":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://youtube.com")

       elif user_input == "/open.naver":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://naver.com")

       elif user_input == "/open.google":
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open("https://google.com")

       elif user_input.startswith("https://"):
           print("Bitte warten... Die Seite wird geöffnet.")
           print("Je nach Leistung Ihres Computers kann es einige Sekunden dauern.")
           webbrowser.open(user_input)

if language_setting.lower() == "korean":
    korean()
elif language_setting.lower() == "english":
    english()
elif language_setting.lower() == "chinese":
    chinese()
elif language_setting.lower() == "norwegian":
    norwegian()
elif language_setting.lower() == "japanese":
    japanese()
elif language_setting.lower() == "french":
    french()
elif language_setting.lower() == "german":
    german()
else:
    print("Unsupported language. Please restart the program and choose a supported language.")
    print("this program will restart in 5 secondes...")
    time.sleep(5)
    os.execl(sys.executable, sys.executable, *sys.argv)