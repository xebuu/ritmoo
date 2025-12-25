import sqlite3

class Database:
    def __init__(self,db_path: str):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory =sqlite3.Row
    
    def execute(self, sql, params=()):
        cur = self.conn.cursor()
        cur.execute(sql,params)
        self.conn.commit()
        return cur
    
    def query(self, sql, params=()):
        cur = self.conn.cursor()
        cur.execute(sql,params)
        return cur.fetchall()
    
    def close(self) -> None:
        self.conn.close()

