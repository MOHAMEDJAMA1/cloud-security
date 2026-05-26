import sys
import os
sys.path.append(os.path.abspath('.'))
from backend.database import SupabaseManager

db = SupabaseManager()
logs = db.get_latest_logs(limit=2)
print("Logs:", logs)
