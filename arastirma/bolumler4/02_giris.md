## 1. Giriş

Otomatik fundus analizi, orta ve üzeri diyabetik retinopatiyi “sevk edilebilir DR” olarak ikili biçimde saptamak üzere kullanılabilir [1].

Gulshan ve arkadaşları 128.175 retinal görüntüyle geliştirdikleri derin evrişimli ağı EyePACS-1'de 9.963 görüntü/4.997 hasta ve Messidor-2'de 1.748 görüntü/874 hasta üzerinde doğrulamış; sevk edilebilir DR için ROC-AUC değerlerini sırasıyla 0,991 ve 0,990 bildirmiştir [1]. Yüksek özgüllük çalışma noktasında EyePACS-1 için duyarlılık/özgüllük %90,3/%98,1, Messidor-2 için %87,0/%98,5; yüksek duyarlılık çalışma noktasında aynı değerler sırasıyla %97,5/%93,4 ve %96,1/%93,9'dur [1]. Abràmoff ve arkadaşlarının birinci basamakta yürüttüğü 900 katılımcılı pivotal çalışmada analiz edilebilen 819 katılımcı için duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 bulunmuştur [2].

Bu çalışma beş dereceli sınıflandırma uygular. Model seçme ölçütü, sınıflar arasındaki ordinal uzaklığı hesaba katan karesel ağırlıklı kappadır (QWK); hesaplanan diğer ölçütler makro-F1, derece ortalama mutlak hatası, sevk edilebilir DR ROC-AUC, çok sınıflı Brier skoru ve beklenen kalibrasyon hatasıdır. Hasta bazlı veri bölme, dış veri değerlendirmesi, çoklu rastgelelik tohumu eğitimi, topluluk ve TTA, doğrulama verisinde öğrenilen ordinal eşikler ile ONNX dışa aktarma ayrı betiklerde uygulanır.
