import MetaTrader5 as mt5

LOGIN = 105506313
PASSWORD = "BZ57NnRM"
SERVER = "MetaQuotes-Demo"

print("1) initialize with login/server/password, no path")
ok = mt5.initialize(login=LOGIN, server=SERVER, password=PASSWORD)
print("initialize:", ok)
print("last_error:", mt5.last_error())

if ok:
    print("2) terminal_info")
    print(mt5.terminal_info())

    print("3) account_info")
    print(mt5.account_info())

    mt5.shutdown()