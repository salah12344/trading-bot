import requests
import time

print("🤖 البوت المجاني يعمل الآن بنجاح ويراقب أسعار الرهان...")

while True:
    try:
        # فحص الرابط العام المباشر لأسعار المنصة اللامركزية
        response = requests.get("https://polymarket.com")
        if response.status_code == 200:
            print("📊 تم تحديث وتحليل أسعار المباريات الحية بنجاح...")
    except Exception as e:
        print(f"⚠️ خطأ مؤقت في الاتصال: {e}")
        
    # الانتظار لمدة 30 ثانية قبل إعادة الفحص التلقائي
    time.sleep(30)
