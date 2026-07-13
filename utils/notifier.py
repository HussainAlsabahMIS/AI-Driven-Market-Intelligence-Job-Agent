import requests
# ⚠️ تم إزالة التوكن الحقيقي لحماية الخصوصية قبل الرفع على GitHub
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
TELEGRAM_CHAT_ID = "YOUR_TELEGRAM_CHAT_ID"
def match_and_score(job_title, job_description=""):
    title_lower = job_title.lower()
    desc_lower = job_description.lower() if job_description else title_lower
    
    # الكلمات المفتاحية المستهدفة بناءً على طلبك وسيرتك الذاتية
    target_keywords = [
        "data analyst", "business intelligence", "bi developer", "reporting analyst", 
        "business analyst", "sql developer", "database analyst", "database developer", 
        "postgresql", "data engineer", "junior data engineer", "graduate program", 
        "internship", "tamheer", "fresh graduate", "تمهير", "محلل بيانات", "برنامج خريجين"
    ]
    
    # مهارات حسين الأساسية الموثقة في السيرة الذاتية
    my_skills = {
        "sql": "SQL Server / PostgreSQL",
        "power bi": "Power BI (DAX & Power Query)",
        "python": "Python (Pandas)",
        "excel": "Advanced Excel & KPI Dashboards",
        "mis": "MIS Background",
        "reporting": "KPI Reporting & Analytics"
    }
    
    # 1. فحص هل المسمى أو النص ينتمي للفرص المستهدفة
    matched_keyword = None
    for kw in target_keywords:
        if kw in title_lower or kw in desc_lower:
            matched_keyword = kw
            break
            
    if not matched_keyword:
        return None
        
    # 2. استخراج المهارات المقابلة إن وجدت في النص الخارجي
    skills_found = []
    for skill, label in my_skills.items():
        if skill in title_lower or skill in desc_lower:
            skills_found.append(label)
            
    # 3. صياغة سبب مطابقة مرن بصيغة HTML آمنة
    reason = f"<b>🎯 لماذا تطابق ملفك المهني؟</b>\n"
    reason += f"• الوظيفة تطابق الفلتر المستهدف: <code>{matched_keyword.upper()}</code>\n"
    
    if skills_found:
        reason += f"• تتطلب مهارات تمتلكها مباشرة: {', '.join(skills_found)}.\n"
    else:
        # صياغة مخصصة لبرامج الخريجين والتدريب العام المتوافق مع تخصصك
        reason += f"• فرصة ممتازة لبدء مسارك المهني كخريج حديث في نظم المعلومات الإدارية (MIS) وتطبيق مهاراتك في تحليل البيانات (SQL / Power BI)."
    
    return reason

def send_telegram_notification(company, title, location, apply_url, match_reason):
    # تنظيف الرموز الخاصة من النصوص الأساسية تجنباً لكسر الـ HTML الـ Parsing
    clean_company = company.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    clean_title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    clean_location = location.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    
    # صياغة الرسالة النهائية باستخدام الـ HTML الآمنة
    message = (
        f"💼 <b>وظيفة جديدة مكتشفة!</b>\n\n"
        f"🏢 <b>الشركة:</b> {clean_company}\n"
        f"📌 <b>المسمى:</b> {clean_title}\n"
        f"📍 <b>الموقع:</b> {clean_location}\n\n"
        f"{match_reason}\n\n"
        f"🔗 <b>رابط التقديم المباشر:</b>\n{apply_url}"
    )
    
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID, 
        "text": message, 
        "parse_mode": "HTML",
        "disable_web_page_preview": False
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code != 200:
            print(f"❌ فشل إرسال تنبيه تليجرام: {response.text}")
    except Exception as e:
        print(f"❌ خطأ أثناء الاتصال بتليجرام: {e}")