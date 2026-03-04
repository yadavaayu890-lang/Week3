from datetime import *
import pytz
tz_Nepal = pytz.timezone("Asia/Kathmandu")
datetime_Nepal = datetime.now(tz_Nepal)
print(" Nepal time:", datetime_Nepal.strftime("%H:%M:%S"))