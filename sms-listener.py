import subprocess
import json
import time

seen_sms_ids = set()

print("Starting SMS listener... Press Ctrl+C to stop.")

while True:
    try:
        result = subprocess.run(['termux-sms-list', '--limit', '20'], capture_output=True, text=True)
        sms_list = json.loads(result.stdout)

        for sms in sms_list:
            sms_id = sms.get('date')
            if sms_id not in seen_sms_ids:
                seen_sms_ids.add(sms_id)
                print(f"\n📩 New SMS Received!")
                print(f"From: {sms['address']}")
                print(f"Body: {sms['body']}")
                print(f"Date: {sms['date']}")
                print("-"*40)

        time.sleep(5)

    except KeyboardInterrupt:
        print("\nSMS listener stopped.")
        break

    except Exception as e:
        print("Error:", e)
        time.sleep(5)
