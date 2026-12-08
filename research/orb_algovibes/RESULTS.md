# ORB backtest (Algovibes / Zarattini-Aziz rule) - run 2026-12-08 15:57 UTC

Research only. Short samples; not evidence of profitability.

## pionex_QQQX_USDT - stop=plain

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-11-04 -> 2026-12-08 | trades 25 | stop=plain
Win rate 20.0% | targets hit 0 | gross expectancy -0.105R per trade
Median stop distance 0.422% of price -> a 0.10% Pionex round trip costs ~0.24R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              24439.0   -561.0   -21.6     -11.5   -0.61        0.0
video             24392.0   -608.0   -23.2     -11.6   -0.68       50.0
pionex_mk         23364.0  -1636.0   -51.7     -13.6   -2.10     1126.0
pionex            22917.0  -2083.0   -60.7     -14.7   -2.73     1594.0
pionex_spot       21487.0  -3513.0   -80.3     -18.5   -4.82     3094.0
```

## pionex_QQQX_USDT - stop=atr

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-11-24 -> 2026-12-08 | trades 11 | stop=atr
Win rate 9.1% | targets hit 0 | gross expectancy -0.499R per trade
Median stop distance 0.245% of price -> a 0.10% Pionex round trip costs ~0.41R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              23635.0  -1365.0   -76.9      -5.8   -5.02        0.0
video             23604.0  -1396.0   -77.7      -5.9   -5.14       31.0
pionex_mk         22940.0  -2060.0   -89.4      -7.3   -7.76      705.0
pionex            22648.0  -2352.0   -92.4      -8.2   -8.94     1001.0
pionex_spot       21699.0  -3301.0   -97.5     -11.7  -12.88     1965.0
```

## pionex_QQQX_USDT_PERP - stop=plain

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-11-04 -> 2026-12-08 | trades 25 | stop=plain
Win rate 20.0% | targets hit 0 | gross expectancy -0.168R per trade
Median stop distance 0.387% of price -> a 0.10% Pionex round trip costs ~0.26R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              24083.0   -917.0   -33.1     -11.5   -1.20        0.0
video             24038.0   -962.0   -34.4     -11.6   -1.27       48.0
pionex_mk         23051.0  -1949.0   -58.2     -14.0   -2.75     1086.0
pionex            22622.0  -2378.0   -65.8     -15.1   -3.40     1538.0
pionex_spot       21245.0  -3755.0   -82.6     -18.9   -5.55     2988.0
```

## pionex_QQQX_USDT_PERP - stop=atr

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-11-24 -> 2026-12-08 | trades 11 | stop=atr
Win rate 9.1% | targets hit 0 | gross expectancy -0.519R per trade
Median stop distance 0.247% of price -> a 0.10% Pionex round trip costs ~0.41R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              23585.0  -1415.0   -78.1      -5.8   -5.40        0.0
video             23554.0  -1446.0   -78.9      -5.9   -5.52       31.0
pionex_mk         22895.0  -2105.0   -89.9      -7.3   -8.22      701.0
pionex            22605.0  -2395.0   -92.8      -8.3   -9.43      996.0
pionex_spot       21661.0  -3339.0   -97.6     -11.9  -13.49     1955.0
```

## trades_pionex_QQQX_USDT_PERP_atr - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_PERP_atr - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_PERP_plain - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_PERP_plain - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_atr - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_atr - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_plain - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_pionex_QQQX_USDT_plain - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_yahoo_QQQ_atr - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_yahoo_QQQ_atr - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_yahoo_QQQ_plain - stop=plain

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## trades_yahoo_QQQ_plain - stop=atr

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'timestamp'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 160, in <module>
    main()
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 139, in main
    df = load(a.csv, a.tz)
         ^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py", line 46, in load
    ts = pd.to_datetime(df["timestamp"])
                        ~~^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
    raise KeyError(key) from err
KeyError: 'timestamp'
```

## yahoo_QQQ - stop=plain

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-09-15 -> 2026-12-08 | trades 59 | stop=plain
Win rate 27.1% | targets hit 1 | gross expectancy 0.191R per trade
Median stop distance 0.280% of price -> a 0.10% Pionex round trip costs ~0.36R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              27049.0   2049.0    40.9     -10.5    1.27        0.0
video             26909.0   1909.0    37.7     -10.5    1.20      142.0
pionex_mk         23781.0  -1219.0   -19.5     -13.0   -0.57     3313.0
pionex            22503.0  -2497.0   -36.7     -15.4   -1.37     4607.0
pionex_spot       18709.0  -6291.0   -71.6     -27.2   -4.01     8437.0
```

## yahoo_QQQ - stop=atr

```
/home/runner/work/pionex/pionex/research/orb_algovibes/orb_pionex_backtest.py:51: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
  df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
Period 2026-10-05 -> 2026-12-08 | trades 46 | stop=atr
Win rate 15.2% | targets hit 3 | gross expectancy 0.085R per trade
Median stop distance 0.166% of price -> a 0.10% Pionex round trip costs ~0.60R per trade

             final_equity  net_pnl  cagr_%  max_dd_%  sharpe  fees_paid
none              25008.0      8.0     0.2     -11.2    0.16        0.0
video             24877.0   -123.0    -2.8     -11.3    0.07      133.0
pionex_mk         22028.0  -2972.0   -51.4     -14.1   -1.98     3021.0
pionex            20860.0  -4140.0   -64.4     -16.3   -2.90     4204.0
pionex_spot       17388.0  -7612.0   -87.4     -29.6   -5.98     7719.0
```
