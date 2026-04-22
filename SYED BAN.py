import os
import sys
import time
import random
import webbrowser
from colorama import Fore, Style, init

init(autoreset=True)

# --- Palette ---
G = Fore.GREEN + Style.BRIGHT
R = Fore.RED + Style.BRIGHT
W = Fore.WHITE + Style.BRIGHT

SUPPORT_EMAIL = "support@whatsapp.com"
JOIN_LINK = "https://chat.whatsapp.com/IA92loSSrBK0TEZvlubm8Z?mode=gi_t"

# --- Reports Database with Short Labels ---
REPORTS_DATA = {
    "BAN": [
        {"label": "Account Hacked / Identity Theft", "text": "quero que você desative meu número imediatamente fui hackeado tenho medo que alguém possa entrar na minha conta do whatsapp porque tem informações importantes sobre mim o número é: {target}"},
        {"label": "Lost Documents & SIM Card", "text": "Olá, perdi meus documentos junto com meu telefone e cartão SIM. então eu quero que você desative meu número imediatamente fui hackeado tenho medo que alguém possa entrar na minha conta do whatsapp porque tem informações importantes sobre mim o número é: wa.me/{target}"},
        {"label": "Stolen Device (Arabic Request)", "text": "مرحبًا ، لقد فقدت جهازي مؤخرًا وأحتاج إلى إلغاء تنشيط حساب whatsapp الخاص بي حتى أشتري شريحة SIM جديدة! رقمي هو {target}"},
        {"label": "Emergency Account Deactivation", "text": "مرحبًا ، لقد تعرضت لحادث مؤسف أن شخصًا ما سرق هاتفي المحمول لذا لم يعد بإمكاني استخدام حساب WhatsApp الخاص بي. الرجاء إلغاء تنشيط حسابي لأنه لم يعد مستخدمًا ، شكرًا لك. رقمي هو ({target})"}
    ],
    "UNBAN": [
        {"label": "New Number / Industry Account", "text": "Meu número é novo, e com isso acabei de abrir a industria e neste Grupo preciso muito da minha conta, não estou infringindo nenhuma regra da politica de privacidade, por isso solicito a equipe de suporte do whatsapp que tome providências o mais rápido possível para que Posso ter acesso au material do meu grupo em {target}"},
        {"label": "New SIM / Privacy Compliance", "text": "Il mio numero è nuovo, e con quello ho appena aperto il settore e in questo gruppo ho davvero bisogno del mio account, non violo alcuna regola dell'informativa sulla privacy, quindi chiedo al team di supporto di whatsapp di agire il prima possibile in modo che Posso avere accesso al materiale dal mio gruppo è {target}"},
        {"label": "False Block / Twitter Manager", "text": "I'm from Twitter manager. And my WhatsApp account is unlawfully blocked and I have not committed any violation against WhatsApp terms of service. My number: {target}"}
    ],
    "OTP": [
        {"label": "Stolen Phone Deactivation", "text": "فقد الهاتف بسبب سرقته ، يرجى إلغاء تنشيط رقمي من هنا: {target}"},
        {"label": "Lost Phone / Instant Request", "text": "لقد فقدت هاتفي ، يرجى إلغاء تنشيط رقم WhatsApp الخاص بي الآن: {target}"},
        {"label": "Theft Protection (Portuguese)", "text": "Número perdido ou roubado, desative este número: [{target}]"}
    ]
}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_header():
    header = f"""
{R}   _____             _   ____                         _             
{R}  / ____|           | | |  _ \                       (_)            
{R} | (___  _   _  ___ | | | |_) | __ _ _ __  _ __  _ _ __   __ _ 
{R}  \___ \| | | |/ _ \| | |  _  / / _` | '_ \| '_ \| | '_ \ / _` |
{R}  ____) | |_| |  __/| | | |_) | (_| | | | | | | | | | | | (_| |
{R} |_____/ \__, |\___||_| |____/ \__,_|_| |_|_| |_|_|_| |_|\__, |
{R}          __/ |                                           __/ |
{R}         |___/                                           |___/ 
{G}                 >>> SYED BANNING ULTIMATE <<<
    """
    print(header)
    print(f"{R}="*68)
    print(f"{G} > POWERED BY SYED HACKER  |  STATUS: ONLINE")
    print(f"{R}="*68)

def rolling_strike(target):
    print(f"\n{R}[!] STARTING HIGH-SPEED DATA INJECTION...")
    time.sleep(0.5)
    for i in range(1, 81):
        # Fast scrolling lines without stopping
        sys.stdout.write(f"{R}[{G}> STRIKE-{i}{R}] {G}SENDING_PACKET_{random.randint(1000,9999)} {R}>> {W}TARGET:{target}\n")
        sys.stdout.flush()
        time.sleep(0.01)
    print(f"{G}>> ✅ MISSION COMPLETE! EXECUTING SYED COMMAND...")
    time.sleep(1)

def open_email(target, report_text):
    subject = f"Urgent Request: {target}"
    # Formatting for URL
    mail_url = f"mailto:{SUPPORT_EMAIL}?subject={subject.replace(' ', '%20')}&body={report_text.replace(' ', '%20').replace('\\n', '%0A')}"
    webbrowser.open(mail_url)

def main():
    while True:
        clear()
        draw_header()
        print(f"{R}> [{G}01{R}] {G}BANNING SYSTEM")
        print(f"{R}> [{G}02{R}] {G}UNBANNING SYSTEM")
        print(f"{R}> [{G}03{R}] {G}OTP RESET SYSTEM")
        print(f"{R}> [{G}04{R}] {G}JOIN COMMUNITY")
        print(f"{R}> [{G}05{R}] {G}EXIT")
        print(f"{R}-"*68)
        
        choice = input(f"{G}SYED_HACKER{R}@{G}TERMINAL{R}:~# {G}")

        if choice in ["1", "01", "2", "02", "3", "03"]:
            key = "BAN" if choice in ["1","01"] else "UNBAN" if choice in ["2","02"] else "OTP"
            target = input(f"{R}[×] TARGET NUMBER WITH COUNTRY CODE (+92): {G}")
            
            if target:
                clear()
                draw_header()
                print(f"{G}--- SELECT REASON FOR {target} ---")
                for i, item in enumerate(REPORTS_DATA[key], 1):
                    print(f"{R}[{G}{i}{R}] {W}{item['label']}")
                
                sub_choice = int(input(f"\n{G}> CHOOSE OPTION [1-{len(REPORTS_DATA[key])}]: {G}")) - 1
                final_text = REPORTS_DATA[key][sub_choice]['text'].format(target=target)
                
                rolling_strike(target)
                open_email(target, final_text)
                input(f"\n{R}[{G}> PRESS ENTER TO RETURN{R}]")

        elif choice in ["4", "04"]:
            webbrowser.open(JOIN_LINK)
        elif choice in ["5", "05"]:
            break

if __name__ == "__main__":
    main()
