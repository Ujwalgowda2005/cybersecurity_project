import sqlite3
from datetime import datetime,timezone
def connect(path):
 c=sqlite3.connect(path); c.row_factory=sqlite3.Row; return c
def init_db(path):
 with connect(path) as c:
  c.execute("CREATE TABLE IF NOT EXISTS file_operations(id INTEGER PRIMARY KEY,operation TEXT NOT NULL,source_name TEXT NOT NULL,output_name TEXT NOT NULL,size_bytes INTEGER NOT NULL,created_at TEXT NOT NULL)")
  c.execute("CREATE TABLE IF NOT EXISTS application_settings(setting_key TEXT PRIMARY KEY,setting_value TEXT NOT NULL)")
  c.execute("INSERT OR IGNORE INTO application_settings VALUES('schema_version','1')")
def add_operation(path,op,src,out,size):
 with connect(path) as c: c.execute('INSERT INTO file_operations(operation,source_name,output_name,size_bytes,created_at) VALUES(?,?,?,?,?)',(op,src,out,size,datetime.now(timezone.utc).isoformat(timespec='seconds')))
def get_recent_operations(path,limit=10):
 with connect(path) as c: return c.execute('SELECT * FROM file_operations ORDER BY id DESC LIMIT ?',(limit,)).fetchall()
def get_counts(path):
 with connect(path) as c:
  r=c.execute("SELECT SUM(operation='encrypt') e,SUM(operation='decrypt') d FROM file_operations").fetchone(); return {'encrypted':r['e'] or 0,'decrypted':r['d'] or 0}
