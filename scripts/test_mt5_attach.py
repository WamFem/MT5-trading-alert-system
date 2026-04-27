import MetaTrader5 as mt5

print("1) initialize without path")
ok = mt5.initialize()
print("initialize:", ok)
print("last_error:", mt5.last_error())

if ok:
    print("2) version")
    print(mt5.version())

    print("3) terminal_info")
    print(mt5.terminal_info())

    print("4) account_info")
    print(mt5.account_info())

    mt5.shutdown()