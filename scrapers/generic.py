import asyncio
from playwright.async_api import async_playwright
from urllib.parse import urljoin

class GenericScraper:
    def __init__(self):
        self.source_name = "Ultimate Hybrid Scraper"

    async def fetch_company_careers_page(self, company_token, company_name):
        url = f"https://{company_token}.wd3.myworkdayjobs.com/{company_token}"
        if company_token == "aramco": url = "https://www.aramco.com/en/careers/saudi-arabia/join-us"
        elif company_token == "sabic": url = "https://careers.sabic.com"
        
        extracted = []
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(
                    headless=True,
                    args=["--disable-blink-features=AutomationControlled"]
                )
                context = await browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    viewport={"width": 1920, "height": 1080}
                )
                page = await context.new_page()
                await page.evaluate("() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }) }")
                
                print(f"🌐 [متصفح] جاري فتح الموقع الرسمي لـ: {company_name}...")
                await page.goto(url, wait_until="domcontentloaded", timeout=25000)
                
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight / 2)")
                await asyncio.sleep(1.5)
                
                links = await page.query_selector_all("a")
                for link in links:
                    title_text = await link.inner_text()
                    apply_url = await link.get_attribute("href")
                    
                    if title_text and apply_url and len(title_text.strip()) > 5:
                        if apply_url.startswith("/") or not apply_url.startswith("http"):
                            apply_url = urljoin(url, apply_url)
                        
                        if any(x in apply_url.lower() for x in ["job", "career", "vacancy", "apply", "post"]):
                            extracted.append({
                                "company": company_name,
                                "title": title_text.strip().replace("\n", " "),
                                "location": "Saudi Arabia",
                                "url": apply_url,
                                "description": title_text.strip()
                            })
                await browser.close()
        except Exception as e:
            print(f"⚠️ تخطي موقع {company_name} الخارجي (حماية أو بطء استجابة الصفحة)")
            
        return extracted

    async def fetch_channel_jobs(self, url, channel_name):
        extracted = []
        try:
            async with async_playwright() as p:
                # 🧠 تعديل حاسم: إجبار الكروميوم على تجنب أخطاء HTTP2 وتخطي جدران حماية المنصات
                browser = await p.chromium.launch(
                    headless=True, 
                    args=["--disable-blink-features=AutomationControlled", "--disable-http2"]
                )
                context = await browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
                )
                page = await context.new_page()
                
                await page.goto(url, wait_until="domcontentloaded", timeout=30000)
                
                for _ in range(3):
                    await page.evaluate("window.scrollBy(0, 400)")
                    await asyncio.sleep(0.5)
                
                links = await page.query_selector_all("a[href], div[data-url], li[data-job-id]")
                
                for link in links:
                    title_text = await link.inner_text()
                    apply_url = await link.get_attribute("href") or await link.get_attribute("data-url")
                    
                    if title_text and apply_url and len(title_text.strip()) > 5:
                        if apply_url.startswith("/") or not apply_url.startswith("http"):
                            apply_url = urljoin(url, apply_url)
                        
                        if any(x in apply_url.lower() for x in ["/jobs/", "/job/", "vacancy", "career", "apply"]):
                            extracted.append({
                                "company": f"منصة {channel_name}",
                                "title": title_text.strip().replace("\n", " "),
                                "location": "Saudi Arabia",
                                "url": apply_url,
                                "description": title_text.strip()
                            })
                await browser.close()
        except Exception as e:
            print(f"⚠️ خطأ أثناء قشط المنصة المجمعة {channel_name}: {e}")
        return extracted