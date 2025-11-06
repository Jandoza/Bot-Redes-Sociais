from datetime import datetime, timedelta
from bot import SocialMediaBot

def main():
    bot=SocialMediaBot()
    bot.agendar_post("Post de teste #python", datetime.now()+timedelta(seconds=1))
    print('Processando agendamentos...')
    bot.processar()
    bot.curtir('https://instagram.com/p/exemplo')

if __name__=='__main__':
    main()


