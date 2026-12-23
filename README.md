# File Integrity Monitor (FIM)

Python 3 ve Kali Linux ile geliştirilen SHA256 tabanlı
dosya bütünlük izleme aracıdır.

## Özellikler

- SHA256 hash hesaplama
- Alt klasörleri tarama
- Baseline oluşturma
- Eklenen, silinen ve değiştirilen dosyaları tespit etme
- JSON raporlama
- Risk seviyesi ve güvenlik önerileri
- Hata yönetimi

## Kullanım

    python3 fim.py

İlk çalıştırmada baseline oluşturulur.
Sonraki çalıştırmalarda dosya değişiklikleri raporlanır.

Depoda örnek baseline ve test dosyaları hazır bulunmaktadır.
Mevcut test ortamında üç bulgu beklenmektedir.

## Test Sonuçları

| Dosya | Durum | Severity |
|---|---|---|
| logs_64.txt | DELETED | High |
| config_64.txt | MODIFIED | High |
| unknown_64.txt | ADDED | Medium |

## Kullanılan Kütüphaneler

- hashlib
- os
- json
- sys
- datetime

## Sınırlamalar

Araç sürekli izleme yapmaz ve baseline kaydının güvenilirliğine bağlıdır.
Risk seviyeleri değişiklik türüne göre belirlenir.

## Geliştirici

Kayra Oral
