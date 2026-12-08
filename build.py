import os

# My AdMob details
PUBLISHER_ID = "pub-5005820095625003" 
APP_NAME = "Vane-Truth-AI-Agent"

def generate_app_ads():
    # Correct format: Domain, Pub ID, Relationship, Tag ID
    content = f"google.com, {PUBLISHER_ID}, DIRECT, f08c47fec0942fa0\n"
    with open("app-ads.txt", "w", encoding="utf-8") as f:
        f.write(content)
    print("Generated app-ads.txt successfully!")

def generate_index():
    content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{APP_NAME} | Developer Support</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; text-align: center; padding: 50px; background-color: #f3f4f6; }}
        .container {{ max-width: 500px; margin: auto; background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }}
        h1 {{ color: #111827; margin-bottom: 8px; }}
        p {{ color: #4b5563; line-height: 1.5; }}
        .btn {{ display: inline-block; padding: 12px 24px; background: #2563eb; color: white; text-decoration: none; border-radius: 6px; font-weight: bold; margin-top: 16px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{APP_NAME}</h1>
        <p>This is the official developer website for our Android application. For support or privacy questions, please get in touch.</p>
        <a class="btn" href="https://play.google.com/store" target="_blank">Download on Google Play</a>
    </div>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("Generated index.html successfully!")

if __name__ == "__main__":
    generate_app_ads()
    generate_index()
