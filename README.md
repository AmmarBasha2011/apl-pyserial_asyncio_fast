Last updated: 2026-12-11

# مكتبة pyserial_asyncio_fast للغة APL

مكتبة serial_asyncio_fast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serial_asyncio_fast`.

## التثبيت

```
عمار مكتبة تحميل pyserial_asyncio_fast
```

أو من داخل مشروعك:

```apl
استورد serial_asyncio_fast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `serial_asyncio_fast`، فلازم تكون متسطبة:

```
pip install pyserial-asyncio-fast
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 18، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيريال_اسينسيو_فاست_إنشاء_سيريال_كونيكتيون` | `serial_asyncio_fast.create_serial_connection` | دالة |
| `سيريال_اسينسيو_فاست_افتح_سيريال_كونيكتيون` | `serial_asyncio_fast.open_serial_connection` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت` | `serial_asyncio_fast.SerialTransport` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_أغلق` | `serial_asyncio_fast.SerialTransport.close` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ابورت` | `serial_asyncio_fast.SerialTransport.abort` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_اكتب` | `serial_asyncio_fast.SerialTransport.write` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_اكتب_يوف` | `serial_asyncio_fast.SerialTransport.write_eof` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_باوس_ريدينج` | `serial_asyncio_fast.SerialTransport.pause_reading` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_اكتب_بوفير_حجم` | `serial_asyncio_fast.SerialTransport.get_write_buffer_size` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_بروتوكول` | `serial_asyncio_fast.SerialTransport.get_protocol` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_يكسترا_معلومات` | `serial_asyncio_fast.SerialTransport.get_extra_info` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ريسوم_ريدينج` | `serial_asyncio_fast.SerialTransport.resume_reading` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ضبط_اكتب_بوفير_ليميتس` | `serial_asyncio_fast.SerialTransport.set_write_buffer_limits` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ضبط_بروتوكول` | `serial_asyncio_fast.SerialTransport.set_protocol` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_فلوش` | `serial_asyncio_fast.SerialTransport.flush` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_كان_اكتب_يوف` | `serial_asyncio_fast.SerialTransport.can_write_eof` | دالة |
| `سيريال_اسينسيو_فاست_سيريال_ترانسبورت_هل_كلوسينج` | `serial_asyncio_fast.SerialTransport.is_closing` | دالة |
| `سيريال_اسينسيو_فاست_كونيكتيون_فور_سيريال` | `serial_asyncio_fast.connection_for_serial` | دالة |
