import asyncio
import json
import os
from utils.db import init_db, insert_job
from utils.notifier import match_and_score, send_telegram_notification
from scrapers.generic import GenericScraper

async def run_workday(company, scraper, semaphore):
    async with semaphore:
        jobs = await scraper.fetch_company_careers_page(company["token"], company["name"])
        if jobs:
            await process_extracted_jobs(jobs, "Official Website")

async def run_channel(channel, scraper, semaphore):
    async with semaphore:
        print(f"🔍 جاري فحص المنصة المجمعة: {channel['name']}...")
        jobs = await scraper.fetch_channel_jobs(channel["url"], channel["name"])
        if jobs:
            await process_extracted_jobs(jobs, f"Platform ({channel['name']})")

async def process_extracted_jobs(jobs, source):
    for job in jobs:
        match_reason = match_and_score(job["title"], job["description"])
        if match_reason:
            is_new = insert_job(job["company"], job["title"], job["location"], job["url"], source)
            # 🎯 التعديل الحاسم: لا يطبع في التيرمينال إلا إذا كانت الوظيفة جديدة 100% وغير مكررة في قاعدة البيانات
            if is_new:
                print(f"   🎯 فرصة مطابقة جديدة مكتشفة في [{job['company']}]: {job['title']}")
                send_telegram_notification(job["company"], job["title"], job["location"], job["url"], match_reason)

async def main():
    print("🚀 إطلاق نظام الـ AI Job Agent المطور بالمتصفحات وقاعدة البيانات الذكية...")
    init_db()
    
    if not os.path.exists("config.json"):
        print("❌ خطأ: ملف config.json غير موجود!")
        return
        
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)
        
    scraper = GenericScraper()
    semaphore = asyncio.Semaphore(5)
    
    wd_companies = config.get("workday_companies", [])
    wd_tasks = [run_workday(company, scraper, semaphore) for company in wd_companies]
    
    channels = config.get("search_channels", [])
    channel_tasks = [run_channel(channel, scraper, semaphore) for channel in channels]
    
    print(f"⚡ تم جدولة إطلاق المتصفحات الخفية لقشط كافة المواقع والمنصات بالتزامن...")
    await asyncio.gather(*(wd_tasks + channel_tasks))
    print("\n✅ جولة الفحص الشاملة انتهت بنجاح وتغطية السوق 100% بدون تكرار!")

if __name__ == "__main__":
    asyncio.run(main())