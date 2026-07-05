import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

def scrape_website(url):
    """
    ওয়েবসাইট থেকে ডেটা স্ক্র্যাপ করে
    """
    try:
        # ওয়েবসাইট থেকে HTML পান
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # BeautifulSoup দিয়ে HTML পার্স করুন
        soup = BeautifulSoup(response.content, 'html.parser')
        
        return soup
    
    except requests.RequestException as e:
        print(f"ত্রুটি: ওয়েবসাইট থেকে ডেটা আনতে পারলাম না - {e}")
        return None

def extract_data(soup):
    """
    HTML থেকে প্রয়োজনীয় ডেটা বের করে
    """
    data = []
    
    # সমস্ত লিঙ্ক এবং শিরোনাম বের করুন
    for link in soup.find_all('a', limit=10):
        title = link.get_text(strip=True)
        href = link.get('href')
        
        if title and href:
            data.append({
                'title': title,
                'link': href,
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
    
    return data

def save_to_csv(data, filename='scraped_data.csv'):
    """
    ডেটা CSV ফাইলে সেভ করুন
    """
    if not data:
        print("সেভ করার জন্য কোনো ডেটা নেই")
        return
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        
        print(f"✓ ডেটা সফলভাবে {filename} ফাইলে সেভ হয়েছে")
        print(f"✓ মোট {len(data)} টি রেকর্ড সেভ হয়েছে")
    
    except Exception as e:
        print(f"ত্রুটি: ফাইল সেভ করতে পারলাম না - {e}")

def main():
    """
    মূল প্রোগ্রাম
    """
    print("=" * 50)
    print("ওয়েব স্ক্র্যাপিং ডেমো শুরু হচ্ছে...")
    print("=" * 50)
    
    # স্ক্র্যাপ করতে চাওয়া ওয়েবসাইট
    url = "https://example.com"
    
    print(f"\n📥 {url} থেকে ডেটা আনছি...")
    soup = scrape_website(url)
    
    if soup:
        print("✓ ডেটা সফলভাবে আসা হয়েছে")
        
        print("\n📊 ডেটা প্রসেসিং করছি...")
        data = extract_data(soup)
        
        if data:
            print(f"✓ {len(data)} টি আইটেম বের করা হয়েছে")
            
            print("\n💾 ডেটা সেভ করছি...")
            save_to_csv(data)
        else:
            print("⚠ কোনো ডেটা বের করা যায়নি")
    else:
        print("❌ স্ক্র্যাপিং ব্যর্থ হয়েছে")
    
    print("\n" + "=" * 50)
    print("প্রোগ্রাম শেষ হয়েছে")
    print("=" * 50)

if __name__ == "__main__":
    main()
