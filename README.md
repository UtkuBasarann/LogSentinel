# LogSentinel

Sunucu loglarını okuyup çok fazla istek yapan IP'leri tespit eder. Ayrıca bu IP’lerin ülkesini gösterir, haritada işaretler, grafik çıkartır ve istersen e-posta ile de gönderir.

## Ne Yapar?

- Log dosyasından IP ve istekleri çeker
- Aynı IP’den 10’dan fazla istek varsa şüpheli olarak işaretler
- Şüpheli IP’lerin ülkesini bulur (ip-api.com)
- Haritada işaretler (`ip_map.html`)
- IP frekans grafiği üretir (`ip_frekans.png`)
- E-posta bildirimi gönderir (Gmail üzerinden)

## Kullanım

```bash
pip install -r requirements.txt
python main.py
```

Log dosyası olarak `logsample/apache.log` gibi bir dosya girmen istenir.

## Ekstra Gerekenler

- Harita için: `folium`
- Grafik için: `matplotlib`
- E-posta için: Gmail hesabı + şifre (Uygulama şifresi önerilir)

## Klasörler

```
analyzer/
├── parser.py
├── anomaly_detector.py
├── geoip_lookup.py
├── geoip_map.py
├── email_alert.py
└── ip_plot.py
```
