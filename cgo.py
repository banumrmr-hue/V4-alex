import sys
import os
import signal
import threading
import hashlib
import tempfile
import inspect
import webbrowser
from datetime import datetime, timedelta

_A = None
_K = "__main__"
EXPIRY_DATETIME = '2026-06-12 09:50 AM'

_original_datetime_now = datetime.now
_original_os_kill = os.kill
_original_signal_signal = signal.signal
_original_exit = sys.exit
_original_os_exit = os._exit

def open_telegram():
    try:
        webbrowser.open("https://t.me/aadarshpy")
    except:
        pass

def _freeze_function(func):
    try:
        func.__dict__ = {}
    except:
        pass

for f in [_original_datetime_now, _original_os_kill, _original_signal_signal, _original_exit, _original_os_exit]:
    _freeze_function(f)

def _check_debugger():
    if sys.gettrace() is not None or sys.getprofile() is not None:
        print("Contact : @aadarshpy")
        return True
    return False

def _get_self_code_hash():
    try:
        with open(__file__, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except:
        return None

_SELF_HASH = _get_self_code_hash()

def _check_code_integrity():
    if _SELF_HASH is not None:
        current_hash = _get_self_code_hash()
        if current_hash != _SELF_HASH:
            print("Contact : @aadarshpy")
            return False
    return True

def _get_secure_time():
    try:
        import urllib.request
        with urllib.request.urlopen('http://worldtimeapi.org/api/timezone/Etc/UTC', timeout=2) as f:
            data = f.read().decode()
            import json
            dt_str = json.loads(data)['datetime']
            return datetime.strptime(dt_str[:19], '%Y-%m-%dT%H:%M:%S')
    except:
        return _original_datetime_now()

def _convert_to_24_hour(datetime_str):
    return datetime.strptime(datetime_str, '%Y-%m-%d %I:%M %p')

def _check_time_tamper(expiry_datetime_str):
    expiry_datetime = _convert_to_24_hour(expiry_datetime_str)
    current_datetime = _get_secure_time()
    token_file = os.path.join(tempfile.gettempdir(), '.expiry_token_secure')
    try:
        with open(token_file, 'r') as f:
            last_datetime_str = f.read().strip()
            last_datetime = datetime.strptime(last_datetime_str, '%Y-%m-%d %H:%M:%S')
            if last_datetime > current_datetime:
                print('Contact : @aadarshpy')
                return True
    except:
        pass
    with open(token_file, 'w') as f:
        f.write(current_datetime.strftime('%Y-%m-%d %H:%M:%S'))
    return current_datetime > expiry_datetime

_terminate_flag = False

def _monitor_loop(expiry_datetime_str):
    global _terminate_flag
    while not _terminate_flag:
        try:
            if _check_debugger() or not _check_code_integrity() or _check_time_tamper(expiry_datetime_str):
                print("Contact : @aadarshpy")
                open_telegram()
                _original_os_kill(os.getpid(), signal.SIGKILL)
                _original_os_exit(1)
        except:
            pass
        threading.Event().wait(0.5)

def check_expiry(expiry_datetime_str):
    try:
        for sig in range(1, signal.NSIG):
            if sig not in (signal.SIGKILL, signal.SIGSTOP):
                try:
                    _original_signal_signal(sig, signal.SIG_DFL)
                except:
                    pass

        t = threading.Thread(target=_monitor_loop, args=(expiry_datetime_str,), daemon=True)
        t.start()

        if _check_debugger():
            raise Exception("Contact : @aadarshpy")
        if not _check_code_integrity():
            raise Exception("Contact : @aadarshpy")

        if _check_time_tamper(expiry_datetime_str):
            print('Contact : @aadarshpy')
            open_telegram()
            input('')

            pid = os.getpid()
            try:
                _original_os_kill(pid, signal.SIGKILL)
            except:
                pass
            _original_os_exit(1)
        else:
            return _A
    except Exception as e:
        print(f"Error checking expiry: {e}")
        _original_os_kill(os.getpid(), signal.SIGKILL)
        _original_os_exit(1)

if __name__ == _K:
    check_expiry(EXPIRY_DATETIME)


