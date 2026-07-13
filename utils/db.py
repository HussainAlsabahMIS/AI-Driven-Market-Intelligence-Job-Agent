import sqlite3
import os
import time
from urllib.parse import urlparse, urlunparse

def init_db():
    """تهيئة قاعدة البيانات عند أول تشغيل"""
    if not os.path.exists('data'):
        os.makedirs('data')
        
    conn = sqlite3.connect('data/jobs.db', timeout=20)
    c = conn.cursor()
    
    # إنشاء الجدول إذا لم يكن موجوداً
    c.execute('''CREATE TABLE IF NOT EXISTS jobs 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  company TEXT, title TEXT, location TEXT, 
                  url TEXT UNIQUE, source TEXT)''')
    conn.commit()
    conn.close()

def clean_url(url):
    """تطهير الروابط لمنع التكرار الناتج عن أكواد التتبع"""
    try:
        parsed = urlparse(url)
        # إزالة كافة معاملات الاستعلام (query parameters) للروابط لتوحيدها
        return urlunparse((parsed.scheme, parsed.netloc, parsed.path, '', '', ''))
    except Exception:
        return url

def insert_job(company, title, location, url, source):
    """إدراج وظيفة جديدة في قاعدة البيانات مع معالجة التكرار"""
    cleaned_url = clean_url(url)
    
    for attempt in range(5):
        try:
            conn = sqlite3.connect('data/jobs.db', timeout=20)
            conn.execute("PRAGMA journal_mode=WAL") # تفعيل وضع WAL للأداء العالي
            c = conn.cursor()
            
            c.execute("INSERT INTO jobs (company, title, location, url, source) VALUES (?, ?, ?, ?, ?)", 
                      (company, title, location, cleaned_url, source))
            conn.commit()
            conn.close()
            return True # وظيفة جديدة تمت إضافتها
        except sqlite3.IntegrityError:
            if 'conn' in locals(): conn.close()
            return False # الوظيفة موجودة مسبقاً (تكرار)
        except sqlite3.OperationalError as e:
            if "locked" in str(e).lower():
                time.sleep(0.5) # انتظار نصف ثانية عند القفل
                continue
            if 'conn' in locals(): conn.close()
            raise e
    return False