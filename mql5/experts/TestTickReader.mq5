//+------------------------------------------------------------------+
//| TestTickReader.mq5                                               |
//| Purpose: First MT5 proof-of-work                                 |
//|                                                                  |
//| What it does:                                                    |
//| - Runs as an Expert Advisor on a chart                           |
//| - Logs startup and shutdown events                               |
//| - Reads and prints live Bid / Ask prices on every tick           |
//|                                                                  |
//| How to use:                                                      |
//| 1. Open MetaEditor from MT5                                      |
//| 2. Create or open this EA file                                   |
//| 3. Compile it                                                    |
//| 4. Attach it to a live chart (EURUSD recommended first)          |
//| 5. Watch the "Experts" and "Journal" tabs in MT5                 |
//+------------------------------------------------------------------+
#property strict

input bool PrintEveryTick = true;   // If true, print every incoming tick
input bool PrintSpread    = true;   // If true, also print spread

int OnInit()
{
   Print("=== TestTickReader initialized successfully ===");
   Print("Symbol: ", _Symbol);
   Print("Digits: ", _Digits);
   Print("Point: ", _Point);

   return(INIT_SUCCEEDED);
}

void OnDeinit(const int reason)
{
   Print("=== TestTickReader stopped. Reason code: ", reason, " ===");
}

void OnTick()
{
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);

   if(bid <= 0 || ask <= 0)
   {
      Print("Failed to read Bid/Ask for symbol: ", _Symbol);
      return;
   }

   if(PrintEveryTick)
   {
      if(PrintSpread)
      {
         double spread_points = (ask - bid) / _Point;

         Print(
            "TICK | Symbol=", _Symbol,
            " | Bid=", DoubleToString(bid, _Digits),
            " | Ask=", DoubleToString(ask, _Digits),
            " | Spread(points)=", DoubleToString(spread_points, 2)
         );
      }
      else
      {
         Print(
            "TICK | Symbol=", _Symbol,
            " | Bid=", DoubleToString(bid, _Digits),
            " | Ask=", DoubleToString(ask, _Digits)
         );
      }
   }
}