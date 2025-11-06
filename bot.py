"""Bot de Automação (demo)"""
import sqlite3, time, random
from datetime import datetime, timedelta

class SocialMediaBot:
    def __init__(self, db_path='bot.db'):
        self.db=sqlite3.connect(db_path)
        c=self.db.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY, conteudo TEXT, data DATETIME, status TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS interacoes(id INTEGER PRIMARY KEY, tipo TEXT, alvo TEXT, data DATETIME)")
        self.db.commit()
    def agendar_post(self, conteudo, quando):
        self.db.execute("INSERT INTO posts(conteudo,data,status) VALUES (?,?,?)", (conteudo, quando, 'pendente')); self.db.commit()
    def processar(self):
        agora=datetime.now();
        for (pid,conteudo,data,status) in self.db.execute("SELECT id,conteudo,data,status FROM posts WHERE status='pendente' AND datetime(data)<=datetime(?)", (agora,)):
            print(f'Publicando: {conteudo[:40]}...'); time.sleep(random.uniform(0.5,1.2))
            self.db.execute("UPDATE posts SET status='publicado' WHERE id=?", (pid,)); self.db.commit()
    def curtir(self, url):
        self.db.execute("INSERT INTO interacoes(tipo,alvo,data) VALUES (?,?,datetime('now'))", ('curtida', url)); self.db.commit(); print('Curtiu', url)


