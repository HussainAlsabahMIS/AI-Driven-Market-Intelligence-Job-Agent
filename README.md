\# AI-Driven Market Intelligence \& Job Agent 🚀💼



An automated, high-concurrency data pipeline engineered in \*\*Python\*\* using \*\*Playwright\*\* to scrape, aggregate, and filter live Management Information Systems (MIS) and Data Analytics job opportunities from 70+ corporate sites and multiple aggregators across Saudi Arabia simultaneously.



\## 🛠️ Tech Stack \& Architecture

\- \*\*Language:\*\* Python (Asyncio)

\- \*\*Scraping Engine:\*\* Playwright (Stealth mode \& customized HTTP/1.1 fallback)

\- \*\*Database:\*\* SQLite (Configured with WAL mode for concurrency)

\- \*\*Notifications:\*\* Telegram Bot API Integration



\## ⚙️ How It Works

1\. Runs concurrently via `asyncio.gather` using a structural semaphore to scan multiple job boards cleanly.

2\. Implements a customized URL cleaning algorithm to strip tracking metrics and prevent duplicated alerts.

3\. Automatically triggers daily on Windows environments using Task Scheduler.



\## 🚀 Setup Instructions

1\. Clone this repository.

2\. Install dependencies: `pip install playwright requests` and run `playwright install`.

3\. Configure your Telegram Bot credentials inside `utils/notifier.py`.

4\. Run `python main.py` to launch the agent.

