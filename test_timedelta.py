from datetime import datetime, timedelta
t1 = datetime.fromisoformat('2026-05-13T12:29:06.387175+00:00')
t2 = datetime.fromisoformat('2026-05-13T12:29:08.387175+00:00')
print(t2 - t1 <= timedelta(minutes=5))
