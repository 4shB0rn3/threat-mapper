print("=" * 50)
print("  ThreatMapper Setup Verification")
print("=" * 50)

try:
    import flask
    print(f"✅ Flask {flask.__version__}")
except ImportError:
    print("❌ Flask not installed")

try:
    import requests
    print(f"✅ Requests {requests.__version__}")
except ImportError:
    print("❌ Requests not installed")

try:
    import bs4
    print(f"✅ BeautifulSoup {bs4.__version__}")
except ImportError:
    print("❌ BeautifulSoup not installed")

try:
    import sqlalchemy
    print(f"✅ SQLAlchemy {sqlalchemy.__version__}")
except ImportError:
    print("❌ SQLAlchemy not installed")

try:
    import dotenv
    print("✅ python-dotenv")
except ImportError:
    print("❌ python-dotenv not installed")

try:
    import dns.resolver
    print("✅ dnspython")
except ImportError:
    print("❌ dnspython not installed")

try:
    import shodan
    print("✅ Shodan")
except ImportError:
    print("❌ Shodan not installed")

try:
    import openai
    print("✅ OpenAI SDK for Kimi")
except ImportError:
    print("❌ OpenAI Kimi not installed")

print("=" * 50)

from config import Config
Config.validate()

print("=" * 50)

import os
mitre_path = os.path.join("backend", "data", "mitre_attack.json")
if os.path.exists(mitre_path):
    size_mb = os.path.getsize(mitre_path) / (1024 * 1024)
    print(f"✅ MITRE ATT&CK dataset found ({size_mb:.1f} MB)")
else:
    print("❌ MITRE ATT&CK dataset not found (download it — see setup guide)")


print("=" * 50)
print("\nIf all checks show ✅, you're ready to start building!")