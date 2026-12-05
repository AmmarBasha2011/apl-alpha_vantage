"""مولّد تلقائياً — مكتبة alpha_vantage لـ APL.

مكتبة alpha_vantage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alpha_vantage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALPHA_VANTAGE_FUNCS = {
    "الفا_فانتاج_اسينك_سوبورت_الفافانتاج_الفا_فانتاج": "alpha_vantage.async_support.alphavantage.AlphaVantage",
    "الفا_فانتاج_اسينك_سوبورت_الفافانتاج_الفا_فانتاج_أغلق": "alpha_vantage.async_support.alphavantage.AlphaVantage.close",
    "الفا_فانتاج_اسينك_سوبورت_الفافانتاج_الفا_فانتاج_ضبط_بروكسي": "alpha_vantage.async_support.alphavantage.AlphaVantage.set_proxy",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس": "alpha_vantage.async_support.techindicators.TechIndicators",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ابو": "alpha_vantage.async_support.techindicators.TechIndicators.get_apo",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_اتر": "alpha_vantage.async_support.techindicators.TechIndicators.get_atr",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_اد": "alpha_vantage.async_support.techindicators.TechIndicators.get_ad",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادكس": "alpha_vantage.async_support.techindicators.TechIndicators.get_adx",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادكسر": "alpha_vantage.async_support.techindicators.TechIndicators.get_adxr",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادوسك": "alpha_vantage.async_support.techindicators.TechIndicators.get_adosc",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ارون": "alpha_vantage.async_support.techindicators.TechIndicators.get_aroon",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ارونوسك": "alpha_vantage.async_support.techindicators.TechIndicators.get_aroonosc",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_باندس": "alpha_vantage.async_support.techindicators.TechIndicators.get_bbands",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_بو": "alpha_vantage.async_support.techindicators.TechIndicators.get_ppo",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_بوب": "alpha_vantage.async_support.techindicators.TechIndicators.get_bop",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ت_3": "alpha_vantage.async_support.techindicators.TechIndicators.get_t3",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ترانج": "alpha_vantage.async_support.techindicators.TechIndicators.get_trange",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تريكس": "alpha_vantage.async_support.techindicators.TechIndicators.get_trix",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تريما": "alpha_vantage.async_support.techindicators.TechIndicators.get_trima",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تيما": "alpha_vantage.async_support.techindicators.TechIndicators.get_tema",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_دكس": "alpha_vantage.async_support.techindicators.TechIndicators.get_dx",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ديما": "alpha_vantage.async_support.techindicators.TechIndicators.get_dema",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_رسي": "alpha_vantage.async_support.techindicators.TechIndicators.get_rsi",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_روك": "alpha_vantage.async_support.techindicators.TechIndicators.get_roc",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_روكر": "alpha_vantage.async_support.techindicators.TechIndicators.get_rocr",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_زائد_دم": "alpha_vantage.async_support.techindicators.TechIndicators.get_plus_dm",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_زائد_دي": "alpha_vantage.async_support.techindicators.TechIndicators.get_plus_di",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_سار": "alpha_vantage.async_support.techindicators.TechIndicators.get_sar",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتش": "alpha_vantage.async_support.techindicators.TechIndicators.get_stoch",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتشرسي": "alpha_vantage.async_support.techindicators.TechIndicators.get_stochrsi",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتشف": "alpha_vantage.async_support.techindicators.TechIndicators.get_stochf",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_سما": "alpha_vantage.async_support.techindicators.TechIndicators.get_sma",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_فواب": "alpha_vantage.async_support.techindicators.TechIndicators.get_vwap",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كاما": "alpha_vantage.async_support.techindicators.TechIndicators.get_kama",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كسي": "alpha_vantage.async_support.techindicators.TechIndicators.get_cci",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كمو": "alpha_vantage.async_support.techindicators.TechIndicators.get_cmo",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماكد": "alpha_vantage.async_support.techindicators.TechIndicators.get_macd",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماكديكست": "alpha_vantage.async_support.techindicators.TechIndicators.get_macdext",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماما": "alpha_vantage.async_support.techindicators.TechIndicators.get_mama",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_مفي": "alpha_vantage.async_support.techindicators.TechIndicators.get_mfi",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_موم": "alpha_vantage.async_support.techindicators.TechIndicators.get_mom",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ميدبريك": "alpha_vantage.async_support.techindicators.TechIndicators.get_midprice",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ميدبوينت": "alpha_vantage.async_support.techindicators.TechIndicators.get_midpoint",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناتر": "alpha_vantage.async_support.techindicators.TechIndicators.get_natr",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناقص_دم": "alpha_vantage.async_support.techindicators.TechIndicators.get_minus_dm",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناقص_دي": "alpha_vantage.async_support.techindicators.TechIndicators.get_minus_di",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_تريندلين": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_trendline",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_تريندمود": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_trendmode",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_دكبيريود": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_dcperiod",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_دكفاس": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_dcphase",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_سين": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_sine",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_فاسور": "alpha_vantage.async_support.techindicators.TechIndicators.get_ht_phasor",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_وبف": "alpha_vantage.async_support.techindicators.TechIndicators.get_obv",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ولتوسك": "alpha_vantage.async_support.techindicators.TechIndicators.get_ultosc",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_وما": "alpha_vantage.async_support.techindicators.TechIndicators.get_wma",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ويلر": "alpha_vantage.async_support.techindicators.TechIndicators.get_willr",
    "الفا_فانتاج_اسينك_سوبورت_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_يما": "alpha_vantage.async_support.techindicators.TechIndicators.get_ema",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس": "alpha_vantage.async_support.timeseries.TimeSeries",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ديلي": "alpha_vantage.async_support.timeseries.TimeSeries.get_daily",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ديلي_ادجوستيد": "alpha_vantage.async_support.timeseries.TimeSeries.get_daily_adjusted",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_سيمبول_سيرتش": "alpha_vantage.async_support.timeseries.TimeSeries.get_symbol_search",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_كوت_يندبوينت": "alpha_vantage.async_support.timeseries.TimeSeries.get_quote_endpoint",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ماركيت_ستاتوس": "alpha_vantage.async_support.timeseries.TimeSeries.get_market_status",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_مونثلي": "alpha_vantage.async_support.timeseries.TimeSeries.get_monthly",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_مونثلي_ادجوستيد": "alpha_vantage.async_support.timeseries.TimeSeries.get_monthly_adjusted",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ويكلي": "alpha_vantage.async_support.timeseries.TimeSeries.get_weekly",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ويكلي_ادجوستيد": "alpha_vantage.async_support.timeseries.TimeSeries.get_weekly_adjusted",
    "الفا_فانتاج_اسينك_سوبورت_تيميسيريس_وقت_سيريس_جلب_ينترادي": "alpha_vantage.async_support.timeseries.TimeSeries.get_intraday",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج": "alpha_vantage.async_support.foreignexchange.ForeignExchange",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ديلي": "alpha_vantage.async_support.foreignexchange.ForeignExchange.get_currency_exchange_daily",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_معدل": "alpha_vantage.async_support.foreignexchange.ForeignExchange.get_currency_exchange_rate",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_مونثلي": "alpha_vantage.async_support.foreignexchange.ForeignExchange.get_currency_exchange_monthly",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ويكلي": "alpha_vantage.async_support.foreignexchange.ForeignExchange.get_currency_exchange_weekly",
    "الفا_فانتاج_اسينك_سوبورت_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ينترادي": "alpha_vantage.async_support.foreignexchange.ForeignExchange.get_currency_exchange_intraday",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_ديلي": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies.get_digital_currency_daily",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_مونثلي": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies.get_digital_currency_monthly",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_ويكلي": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies.get_digital_currency_weekly",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_يكستشانج_معدل": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies.get_digital_currency_exchange_rate",
    "الفا_فانتاج_اسينك_سوبورت_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_كريبتو_ينترادي": "alpha_vantage.async_support.cryptocurrencies.CryptoCurrencies.get_crypto_intraday",
    "الفا_فانتاج_الفافانتاج_الفا_فانتاج": "alpha_vantage.alphavantage.AlphaVantage",
    "الفا_فانتاج_الفافانتاج_الفا_فانتاج_ضبط_بروكسي": "alpha_vantage.alphavantage.AlphaVantage.set_proxy",
    "الفا_فانتاج_الفافانتاج_الفا_فانتاج_طبّق_إلى_ماتيب": "alpha_vantage.alphavantage.AlphaVantage.map_to_matype",
    "الفا_فانتاج_الفينتيليجينك_الفا_ينتيليجينك": "alpha_vantage.alphaintelligence.AlphaIntelligence",
    "الفا_فانتاج_الفينتيليجينك_الفا_ينتيليجينك_جلب_توب_جينيرس": "alpha_vantage.alphaintelligence.AlphaIntelligence.get_top_gainers",
    "الفا_فانتاج_الفينتيليجينك_الفا_ينتيليجينك_جلب_توب_لوسيرس": "alpha_vantage.alphaintelligence.AlphaIntelligence.get_top_losers",
    "الفا_فانتاج_الفينتيليجينك_الفا_ينتيليجينك_جلب_موست_اكتيف": "alpha_vantage.alphaintelligence.AlphaIntelligence.get_most_active",
    "الفا_فانتاج_الفينتيليجينك_الفا_ينتيليجينك_جلب_نيوس_سينتيمينت": "alpha_vantage.alphaintelligence.AlphaIntelligence.get_news_sentiment",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس": "alpha_vantage.techindicators.TechIndicators",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ابو": "alpha_vantage.techindicators.TechIndicators.get_apo",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_اتر": "alpha_vantage.techindicators.TechIndicators.get_atr",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_اد": "alpha_vantage.techindicators.TechIndicators.get_ad",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادكس": "alpha_vantage.techindicators.TechIndicators.get_adx",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادكسر": "alpha_vantage.techindicators.TechIndicators.get_adxr",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ادوسك": "alpha_vantage.techindicators.TechIndicators.get_adosc",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ارون": "alpha_vantage.techindicators.TechIndicators.get_aroon",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ارونوسك": "alpha_vantage.techindicators.TechIndicators.get_aroonosc",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_باندس": "alpha_vantage.techindicators.TechIndicators.get_bbands",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_بو": "alpha_vantage.techindicators.TechIndicators.get_ppo",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_بوب": "alpha_vantage.techindicators.TechIndicators.get_bop",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ت_3": "alpha_vantage.techindicators.TechIndicators.get_t3",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ترانج": "alpha_vantage.techindicators.TechIndicators.get_trange",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تريكس": "alpha_vantage.techindicators.TechIndicators.get_trix",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تريما": "alpha_vantage.techindicators.TechIndicators.get_trima",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_تيما": "alpha_vantage.techindicators.TechIndicators.get_tema",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_دكس": "alpha_vantage.techindicators.TechIndicators.get_dx",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ديما": "alpha_vantage.techindicators.TechIndicators.get_dema",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_رسي": "alpha_vantage.techindicators.TechIndicators.get_rsi",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_روك": "alpha_vantage.techindicators.TechIndicators.get_roc",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_روكر": "alpha_vantage.techindicators.TechIndicators.get_rocr",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_زائد_دم": "alpha_vantage.techindicators.TechIndicators.get_plus_dm",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_زائد_دي": "alpha_vantage.techindicators.TechIndicators.get_plus_di",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_سار": "alpha_vantage.techindicators.TechIndicators.get_sar",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتش": "alpha_vantage.techindicators.TechIndicators.get_stoch",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتشرسي": "alpha_vantage.techindicators.TechIndicators.get_stochrsi",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ستوتشف": "alpha_vantage.techindicators.TechIndicators.get_stochf",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_سما": "alpha_vantage.techindicators.TechIndicators.get_sma",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_فواب": "alpha_vantage.techindicators.TechIndicators.get_vwap",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كاما": "alpha_vantage.techindicators.TechIndicators.get_kama",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كسي": "alpha_vantage.techindicators.TechIndicators.get_cci",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_كمو": "alpha_vantage.techindicators.TechIndicators.get_cmo",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماكد": "alpha_vantage.techindicators.TechIndicators.get_macd",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماكديكست": "alpha_vantage.techindicators.TechIndicators.get_macdext",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ماما": "alpha_vantage.techindicators.TechIndicators.get_mama",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_مفي": "alpha_vantage.techindicators.TechIndicators.get_mfi",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_موم": "alpha_vantage.techindicators.TechIndicators.get_mom",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ميدبريك": "alpha_vantage.techindicators.TechIndicators.get_midprice",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ميدبوينت": "alpha_vantage.techindicators.TechIndicators.get_midpoint",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناتر": "alpha_vantage.techindicators.TechIndicators.get_natr",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناقص_دم": "alpha_vantage.techindicators.TechIndicators.get_minus_dm",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ناقص_دي": "alpha_vantage.techindicators.TechIndicators.get_minus_di",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_تريندلين": "alpha_vantage.techindicators.TechIndicators.get_ht_trendline",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_تريندمود": "alpha_vantage.techindicators.TechIndicators.get_ht_trendmode",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_دكبيريود": "alpha_vantage.techindicators.TechIndicators.get_ht_dcperiod",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_دكفاس": "alpha_vantage.techindicators.TechIndicators.get_ht_dcphase",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_سين": "alpha_vantage.techindicators.TechIndicators.get_ht_sine",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_هت_فاسور": "alpha_vantage.techindicators.TechIndicators.get_ht_phasor",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_وبف": "alpha_vantage.techindicators.TechIndicators.get_obv",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ولتوسك": "alpha_vantage.techindicators.TechIndicators.get_ultosc",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_وما": "alpha_vantage.techindicators.TechIndicators.get_wma",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_ويلر": "alpha_vantage.techindicators.TechIndicators.get_willr",
    "الفا_فانتاج_تيتشينديكاتورس_تيتش_ينديكاتورس_جلب_يما": "alpha_vantage.techindicators.TechIndicators.get_ema",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس": "alpha_vantage.timeseries.TimeSeries",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ديلي": "alpha_vantage.timeseries.TimeSeries.get_daily",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ديلي_ادجوستيد": "alpha_vantage.timeseries.TimeSeries.get_daily_adjusted",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_سيمبول_سيرتش": "alpha_vantage.timeseries.TimeSeries.get_symbol_search",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_كوت_يندبوينت": "alpha_vantage.timeseries.TimeSeries.get_quote_endpoint",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ماركيت_ستاتوس": "alpha_vantage.timeseries.TimeSeries.get_market_status",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_مونثلي": "alpha_vantage.timeseries.TimeSeries.get_monthly",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_مونثلي_ادجوستيد": "alpha_vantage.timeseries.TimeSeries.get_monthly_adjusted",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ويكلي": "alpha_vantage.timeseries.TimeSeries.get_weekly",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ويكلي_ادجوستيد": "alpha_vantage.timeseries.TimeSeries.get_weekly_adjusted",
    "الفا_فانتاج_تيميسيريس_وقت_سيريس_جلب_ينترادي": "alpha_vantage.timeseries.TimeSeries.get_intraday",
    "الفا_فانتاج_خيارات_خيارات": "alpha_vantage.options.Options",
    "الفا_فانتاج_خيارات_خيارات_جلب_ريلتيم_خيارات": "alpha_vantage.options.Options.get_realtime_options",
    "الفا_فانتاج_خيارات_خيارات_جلب_هيستوريكال_خيارات": "alpha_vantage.options.Options.get_historical_options",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج": "alpha_vantage.foreignexchange.ForeignExchange",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ديلي": "alpha_vantage.foreignexchange.ForeignExchange.get_currency_exchange_daily",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_معدل": "alpha_vantage.foreignexchange.ForeignExchange.get_currency_exchange_rate",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_مونثلي": "alpha_vantage.foreignexchange.ForeignExchange.get_currency_exchange_monthly",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ويكلي": "alpha_vantage.foreignexchange.ForeignExchange.get_currency_exchange_weekly",
    "الفا_فانتاج_فوريجنيكستشانج_فوريجن_يكستشانج_جلب_كورينسي_يكستشانج_ينترادي": "alpha_vantage.foreignexchange.ForeignExchange.get_currency_exchange_intraday",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات": "alpha_vantage.fundamentaldata.FundamentalData",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_بالانك_شيت_انوال": "alpha_vantage.fundamentaldata.FundamentalData.get_balance_sheet_annual",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_بالانك_شيت_كوارتيرلي": "alpha_vantage.fundamentaldata.FundamentalData.get_balance_sheet_quarterly",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_ديفيديندس": "alpha_vantage.fundamentaldata.FundamentalData.get_dividends",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_سبليتس": "alpha_vantage.fundamentaldata.FundamentalData.get_splits",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_كاش_فلو_انوال": "alpha_vantage.fundamentaldata.FundamentalData.get_cash_flow_annual",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_كاش_فلو_كوارتيرلي": "alpha_vantage.fundamentaldata.FundamentalData.get_cash_flow_quarterly",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_كومباني_وفيرفيو": "alpha_vantage.fundamentaldata.FundamentalData.get_company_overview",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_يرنينجس_انوال": "alpha_vantage.fundamentaldata.FundamentalData.get_earnings_annual",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_يرنينجس_كوارتيرلي": "alpha_vantage.fundamentaldata.FundamentalData.get_earnings_quarterly",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_ينكوم_ستاتيمينت_انوال": "alpha_vantage.fundamentaldata.FundamentalData.get_income_statement_annual",
    "الفا_فانتاج_فوندامينتالداتا_فوندامينتال_بيانات_جلب_ينكوم_ستاتيمينت_كوارتيرلي": "alpha_vantage.fundamentaldata.FundamentalData.get_income_statement_quarterly",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس": "alpha_vantage.cryptocurrencies.CryptoCurrencies",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_ديلي": "alpha_vantage.cryptocurrencies.CryptoCurrencies.get_digital_currency_daily",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_مونثلي": "alpha_vantage.cryptocurrencies.CryptoCurrencies.get_digital_currency_monthly",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_ويكلي": "alpha_vantage.cryptocurrencies.CryptoCurrencies.get_digital_currency_weekly",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_ديجيتال_كورينسي_يكستشانج_معدل": "alpha_vantage.cryptocurrencies.CryptoCurrencies.get_digital_currency_exchange_rate",
    "الفا_فانتاج_كريبتوكورينسيس_كريبتو_كورينسيس_جلب_كريبتو_ينترادي": "alpha_vantage.cryptocurrencies.CryptoCurrencies.get_crypto_intraday",
    "الفا_فانتاج_كوموديتيس_كوموديتيس": "alpha_vantage.commodities.Commodities",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_الومينوم": "alpha_vantage.commodities.Commodities.get_aluminum",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_بريك_فهرس": "alpha_vantage.commodities.Commodities.get_price_index",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_برينت": "alpha_vantage.commodities.Commodities.get_brent",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_سوجار": "alpha_vantage.commodities.Commodities.get_sugar",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_طبيعي_جاس": "alpha_vantage.commodities.Commodities.get_natural_gas",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_كوبير": "alpha_vantage.commodities.Commodities.get_copper",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_كوتون": "alpha_vantage.commodities.Commodities.get_cotton",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_كورن": "alpha_vantage.commodities.Commodities.get_corn",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_كوفي": "alpha_vantage.commodities.Commodities.get_coffee",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_وتي": "alpha_vantage.commodities.Commodities.get_wti",
    "الفا_فانتاج_كوموديتيس_كوموديتيس_جلب_وهيت": "alpha_vantage.commodities.Commodities.get_wheat",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس": "alpha_vantage.econindicators.EconIndicators",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_تريسوري_يلد": "alpha_vantage.econindicators.EconIndicators.get_treasury_yield",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_دورابليس": "alpha_vantage.econindicators.EconIndicators.get_durables",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_ريتيل_ساليس": "alpha_vantage.econindicators.EconIndicators.get_retail_sales",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_ريل_جدب": "alpha_vantage.econindicators.EconIndicators.get_real_gdp",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_ريل_جدب_بير_كابيتا": "alpha_vantage.econindicators.EconIndicators.get_real_gdp_per_capita",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_فر": "alpha_vantage.econindicators.EconIndicators.get_ffr",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_كبي": "alpha_vantage.econindicators.EconIndicators.get_cpi",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_نونفارم": "alpha_vantage.econindicators.EconIndicators.get_nonfarm",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_ونيمبلويمينت": "alpha_vantage.econindicators.EconIndicators.get_unemployment",
    "الفا_فانتاج_يكونينديكاتورس_يكون_ينديكاتورس_جلب_ينفلاتيون": "alpha_vantage.econindicators.EconIndicators.get_inflation",
}

ALPHA_VANTAGE_CONSTS = {
}

IMPORT_MODULES = ['alpha_vantage', 'alpha_vantage.alphaintelligence', 'alpha_vantage.alphavantage', 'alpha_vantage.async_support.alphavantage', 'alpha_vantage.async_support.cryptocurrencies', 'alpha_vantage.async_support.foreignexchange', 'alpha_vantage.async_support.techindicators', 'alpha_vantage.async_support.timeseries', 'alpha_vantage.commodities', 'alpha_vantage.cryptocurrencies', 'alpha_vantage.econindicators', 'alpha_vantage.foreignexchange', 'alpha_vantage.fundamentaldata', 'alpha_vantage.options', 'alpha_vantage.techindicators', 'alpha_vantage.timeseries']
IMPORT_CHECK = r"(?<![\w.])(?:alpha_vantage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALPHA_VANTAGE_HELP = [
    "# alpha_vantage - مكتبة alpha_vantage للغة APL",
]

_ALPHA_VANTAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alpha_vantage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALPHA_VANTAGE_CONSTS:
        return ALPHA_VANTAGE_CONSTS[word]
    if word in ALPHA_VANTAGE_FUNCS:
        return ALPHA_VANTAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALPHA_VANTAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALPHA_VANTAGE_TOKEN.sub(_alpha_vantage_replace, text)
