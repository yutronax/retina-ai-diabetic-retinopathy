## 7. Sonuç

Bu çalışmada fundus fotoğraflarından beş sınıflı diyabetik retinopati derecelendirmesi için EfficientNet-B0 tabanlı bir araştırma hattı uygulanmıştır. Hat, yapılandırmada tanımlanan klinik sınıf sırasını korumakta; hasta bazlı grup bölmesi kullanmakta ve hasta kimliği çıkarılamadığında işlemi hata vererek durdurmaktadır. Eğitimde sınıf ağırlıklı çapraz entropi kaybı kullanılmakta ve checkpoint doğrulama QWK değerine göre seçilmektedir. Test hattı QWK, makro-F1, derece MAE, sevk edilebilir diyabetik retinopati ROC-AUC, Brier skoru, beklenen kalibrasyon hatası, sınıf bazlı ölçütler ve hasta düzeyinde bootstrap güven aralıkları üretmektedir.

Test kümesi ve APTOS dış değerlendirmesi için elde edilen ölçümler aşağıda verilmiştir. APTOS tohum 42 değerlendirmesinde uyumlu ve ham sonuçlar ayrı olarak raporlanmıştır.

| Değerlendirme | QWK | Makro-F1 | Derece MAE | Brier | ECE | Sevk edilebilir DR ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Test, tohum 42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 |
| Test, tohum 123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 |
| Test, tohum 456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 |
| APTOS uyumlu, tohum 42 | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |
| APTOS, tohum 123 | 0,843 | 0,470 | 0,378 | 0,484 | 0,068 | 0,962 |
| APTOS, tohum 456 | 0,843 | 0,475 | 0,357 | 0,405 | 0,094 | 0,967 |
| APTOS ham, tohum 42 | -0,174 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |
