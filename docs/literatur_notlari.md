# İlgili Çalışmalar

**Semptom tespiti.** Bizimkine en yakın çalışma NTCIR-13 MedWeb yarışmasıdır (Wakamiya ve ark., 2019). Yarışmada Japonca, İngilizce ve Çince tweet benzeri mesajlar 8 semptom için çok etiketli olarak sınıflandırıldı. En iyi sistem 0,920 F-ölçütüne ulaştı. Dil, etiketler ve metin türü farklı olduğu için bu skor bizimkilerle doğrudan karşılaştırılamaz. Biz DoktorSitesi.com'daki gerçek hasta sorularını kullandık (Bayram, 2024).

**Türkçe dil modelleri.** Çalışmada BERT'in (Devlin ve ark., 2019) Türkçe metinle eğitilmiş hali olan BERTurk'ü kullandık (Schweter, 2020). Türkçe tıbbi metinler için BioBERTurk (Türkmen ve ark., 2023a) ve TurkRadBERT (Türkmen ve ark., 2023b) modelleri de var. İkisi de hekimlerin yazdığı radyoloji raporlarında denendi. TurkRadBERT çalışmasında genel amaçlı BERTurk en iyi sonuç veren iki modelden biriydi. Bizim metinlerimizi ise hastalar yazdı.

**Zayıf denetim.** Wang ve ark. (2019) klinik metinleri kurallarla otomatik etiketleyip bu etiketlerle model eğitti. CNN modeli, kuralların yakalamadığı örüntüleri de öğrendi. Biz de 36.233 eğitim mesajını olumsuzluk kuralı içeren anahtar kelime sözlüğüyle etiketledik. Bizde kazanç çok küçük kaldı: altın test setinde sözlük 0,759, BERTurk 0,764 macro F1 aldı. Olumsuzluk kuralı olmayan sözlük ise 0,792 ile ikisini de geçti.

**Olumsuzluk tespiti.** NegEx, "ateşi yok" gibi ifadeleri düzenli ifadelerle bulur ve taburcu özetlerinde %84,5 kesinliğe ulaşmıştır (Chapman ve ark., 2001). Wu ve ark. (2014) bu tür yöntemlerin, geliştirildikleri alanın dışında başarım kaybettiğini gösterdi. Bizim kuralımız da benzer bir sorun yaşadı: zor örneklerde kesinliği 0,66'dan 0,74'e çıkardı ama duyarlılığı 0,88'den 0,75'e düşürdü. Hasta mesajlarında noktalama az olduğu için kural, başka bir fiilin olumsuzluğunu semptoma bağlayabiliyor.

**Değerlendirme.** Ribeiro ve ark. (2020), genel test skorunun modelin zayıf yanlarını gizleyebileceğini gösterdi ve modelleri olumsuzluk gibi dil olgularına göre ayrı ayrı test etmeyi önerdi. 263 mesajlık zor örnekler setimiz de aynı amaca hizmet ediyor. Etiketleyiciler arası uyumu Cohen kappa ile ölçtük (Cohen, 1960). Pilotta ortalama κ = 0,719 çıktı; Landis ve Koch'un (1977) ölçeğinde bu değer önemli düzeyde uyum demektir.

## Kaynakça

- Bayram, M. A. (2024). *Türkçe Tıbbi Soru-Cevap Veri Seti: 167 Bin Sağlık Sorusu ve Cevabı* [Veri seti]. Zenodo. https://doi.org/10.5281/zenodo.12770916
- Chapman, W. W., Bridewell, W., Hanbury, P., Cooper, G. F., & Buchanan, B. G. (2001). A simple algorithm for identifying negated findings and diseases in discharge summaries. *Journal of Biomedical Informatics, 34*(5), 301–310. https://doi.org/10.1006/jbin.2001.1029
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. *Proceedings of NAACL-HLT 2019*, 4171–4186. https://doi.org/10.18653/v1/N19-1423
- Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics, 33*(1), 159–174. https://doi.org/10.2307/2529310
- Ribeiro, M. T., Wu, T., Guestrin, C., & Singh, S. (2020). Beyond accuracy: Behavioral testing of NLP models with CheckList. *Proceedings of ACL 2020*, 4902–4912. https://doi.org/10.18653/v1/2020.acl-main.442
- Schweter, S. (2020). *BERTurk - BERT models for Turkish* (Sürüm 1.0.0) [Yazılım]. Zenodo. https://doi.org/10.5281/zenodo.3770924
- Türkmen, H., Dikenelli, O., Eraslan, C., Çallı, M. C., & Özbek, S. S. (2023a). BioBERTurk: Exploring Turkish biomedical language model development strategies in low-resource setting. *Journal of Healthcare Informatics Research, 7*(4), 433–446. https://doi.org/10.1007/s41666-023-00140-7
- Türkmen, H., Dikenelli, O., Eraslan, C., Çallı, M. C., & Özbek, S. S. (2023b). Harnessing the power of BERT in the Turkish clinical domain: Pretraining approaches for limited data scenarios. *Proceedings of the 5th Clinical Natural Language Processing Workshop*, 161–170. https://doi.org/10.18653/v1/2023.clinicalnlp-1.22
- Wakamiya, S., Morita, M., Kano, Y., Ohkuma, T., & Aramaki, E. (2019). Tweet classification toward Twitter-based disease surveillance: New data, methods, and evaluations. *Journal of Medical Internet Research, 21*(2), e12783. https://doi.org/10.2196/12783
- Wang, Y., Sohn, S., Liu, S., Shen, F., Wang, L., Atkinson, E. J., Amin, S., & Liu, H. (2019). A clinical text classification paradigm using weak supervision and deep representation. *BMC Medical Informatics and Decision Making, 19*, 1. https://doi.org/10.1186/s12911-018-0723-6
- Wu, S., Miller, T., Masanz, J., Coarr, M., Halgrim, S., Carrell, D., & Clark, C. (2014). Negation's not solved: Generalizability versus optimizability in clinical natural language processing. *PLoS ONE, 9*(11), e112774. https://doi.org/10.1371/journal.pone.0112774
