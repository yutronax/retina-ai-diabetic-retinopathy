WEB_TARAMA: deepwiki
TARIH: 2026-12-21 14:56

Python-Markdown’ın `tables` eklentisi HTML `<table>`, `<thead>` ve `<tbody>` üretir; CSS tarafında baskı ortamı için şu kurallar kullanılabilir:

```css
@media print {
  thead {
    display: table-header-group;
    break-after: avoid;
    page-break-after: avoid; /* eski tarayıcılar */
  }

  table {
    break-inside: avoid;
    page-break-inside: avoid; /* eski tarayıcılar */
  }

  tr {
    break-inside: avoid;
    page-break-inside: avoid;
  }
}
```

`break-inside: avoid` / `page-break-inside: avoid`, tabloyu ve satırları bölünmeden tutmayı talep eder; tablo sayfadan uzunsa tarayıcı bu isteği her zaman uygulayamayabilir. `thead` kuralları başlığın hemen ardından sayfa sonu oluşmasını önlemeye yardımcı olur; başlığın tablodan kopmaması için en önemli kural `thead { page-break-after: avoid; }` olur. 

Depoda Python-Markdown dönüşümü, ilgili CSS, ya da bu kuralları uygulayan bir fonksiyon bulunamadı; dolayısıyla istenen dosya yolu, fonksiyon adı ve yaklaşık satır numarası bu depodan verilemiyor. 

View this search on DeepWiki: https://deepwiki.com/search/2d201f12-54fa-4260-b38f-040cc39b51f6
