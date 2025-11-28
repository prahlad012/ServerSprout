import datetime

def format_bytes(size):
    # Converts bytes to KB/MB/GB string
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return "%3.1f %s" % (size, unit)
        size /= 1024.0

def current_time_str():
    # Returns current date-time as string
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
