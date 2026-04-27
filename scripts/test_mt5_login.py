import MetaTrader5 as mt5

TERMINAL_PATH = r"C:\Program Files\MetaTrader 5\terminal64.exe"
LOGIN = 105506313
PASSWORD = "BZ57NnRM"
SERVER = "MetaQuotes-Demo"

print("1) initialize")
ok = mt5.initialize(path=TERMINAL_PATH)
print("initialize:", ok)
print("last_error:", mt5.last_error())

if ok:
    print("2) terminal_info")
    print(mt5.terminal_info())

    print("3) login")
    logged = mt5.login(LOGIN, password=PASSWORD, server=SERVER)
    print("login:", logged)
    print("last_error:", mt5.last_error())

    print("4) account_info")
    print(mt5.account_info())

    mt5.shutdown()



#to run this is the command: python scripts/test_mt5_login.py