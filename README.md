# Fintech & Crypto Gateway AML Data Generator

Bu proje, Fintech ve Kripto para geçitleri (Crypto Gateways) arasındaki transfer trafiklerini simüle eden, ilişkisel ve anomali içerikli sentetik bir veri üretim aracıdır. Projenin amacı, risk analitiği ve SQL forenzik (forensic) çalışmalarında test ortamı (sandbox) sağlamaktır.

## Veri Seti ve Tablo Yapısı
Betiğin çalıştırılmasıyla birlikte Mayıs-Haziran 2026 zaman aralığını simüle eden 3 ilişkisel tablo (CSV formatında) üretilir:

1. **`users.csv`**: Kullanıcı kayıt tarihleri, KYC durumları ve risk kırılımları.
2. **`fintech_deposits.csv`**: Kullanıcıların dijital cüzdanlarına yaptıkları bakiye yüklemeleri.
3. **`crypto_withdrawals.csv`**: Cüzdandan çıkıp kripto borsalarına (Binance, BTCTurk vb.) yönlendirilen transferler ve hedef cüzdan adresleri.

##  Enjekte Edilen AML Senaryoları
Veri seti %0.2 anomali oranına (imbalance ratio) sahip olup, içerisine kural tabanlı (rule-based) ve SQL tabanlı analizlerle yakalanabilecek iki organize suç ağı gizlenmiştir:

* **Senaryo A (Structuring / Smurfing):** Yasal bildirim sınırlarının altında kalmak amacıyla (96K - 99.5K TL arası) peş peşe para yüklemesi yapıp, fonları bekletmeden aynı harici kripto adresine transfer eden organize hesaplar.
* **Senaryo B (Money Mule / Rapid In-Out):** Platforma yeni kaydolup (Cold-Start), sisteme tek seferde yüksek hacimli fon sokan ve dakikalar içinde paranın %99'unu tek bir ana cüzdana aktararak sistemi köprü olarak kullanan katır hesaplar.

##  Kullanım
Projeyi klonladıktan sonra bağımlılıkları yükleyin ve scripti çalıştırın:

```bash
pip install pandas numpy
python generate_mock_data.py
