# API Security 101

## API Güvenliği Nedir?

API (Uygulama Programlama Arayüzü), farklı yazılımların birbiriyle iletişim kurmasını sağlayan bir arayüzdür. API güvenliği, bu iletişim sırasında verilerin korunmasını ve yetkisiz erişimlerin engellenmesini sağlamak için alınan önlemleri ifade eder. API güvenliği, kullanıcı verilerinin gizliliğini ve bütünlüğünü korumak için kritik bir öneme sahiptir.

## API Güvenliği Nasıl Sağlanır?

API güvenliğini sağlamak için aşağıdaki yöntemler kullanılabilir:

1. **Kimlik Doğrulama (Authentication):** API'ye erişim sağlamak isteyen kullanıcıların kimliklerini doğrulamak için kullanılır. Bu projede OAuth2 protokolü kullanılarak bir kimlik doğrulama mekanizması uygulanmıştır.

2. **Yetkilendirme (Authorization):** Kullanıcıların yalnızca yetkili oldukları kaynaklara erişmesini sağlamak için kullanılır. Bu projede, kimlik doğrulama sonrası kullanıcıların yetkileri kontrol edilmektedir.

3. **Rate Limiting:** API'ye yapılan isteklerin sayısını sınırlayarak kötüye kullanımı ve DDoS saldırılarını önler. Bu projede, `slowapi` kütüphanesi kullanılarak bir rate limiting mekanizması uygulanmıştır.

4. **Güvenilir Hostlar:** API'ye yalnızca belirli hostlardan erişime izin verilerek güvenlik artırılabilir. Bu projede, `TrustedHostMiddleware` kullanılarak yalnızca belirli hostlardan gelen istekler kabul edilmektedir.

## Bu Projede Neler Yaptık?

Bu projede, FastAPI kullanılarak temel bir API güvenliği örneği oluşturulmuştur. Projede aşağıdaki özellikler bulunmaktadır:

- **Kimlik Doğrulama:** OAuth2 protokolü kullanılarak bir kimlik doğrulama mekanizması oluşturulmuştur. Kullanıcılar, bir token alarak API'ye erişim sağlayabilir.
- **Rate Limiting:** Kullanıcıların API'ye belirli bir süre içinde yapabileceği istek sayısı sınırlandırılmıştır (örneğin, dakikada 5 istek).
- **Güvenilir Hostlar:** API'ye yalnızca belirli hostlardan erişime izin verilmiştir.

## Projeyi Çalıştırma

1. Gerekli bağımlılıkları yüklemek için aşağıdaki komutu çalıştırın:

   ```bash
   pip install -r requirements.txt
   ```

2. Uygulamayı başlatmak için şu komutu çalıştırın:

   ```bash
   uvicorn main:app --reload
   ```

3. Uygulama çalıştıktan sonra, aşağıdaki URL'yi ziyaret ederek API dokümantasyonuna erişebilirsiniz:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Aşağıda API'nin Swagger arayüzü gösterilmektedir:

![Swagger Arayüzü](image.png)

## Katkıda Bulunmak

Projeye katkıda bulunmak isterseniz aşağıdaki adımları takip edebilirsiniz:

1. Bu projeyi fork edin.
2. Yeni bir branch oluşturun:
   ```bash
   git checkout -b yeni-ozellik
   ```
3. Yaptığınız değişiklikleri commit edin:
   ```bash
   git commit -m "Yeni özellik eklendi"
   ```
4. Branch'inizi push edin:
   ```bash
   git push origin yeni-ozellik
   ```
5. Bir Pull Request (PR) açın.

Her türlü öneri ve katkıya açığız! Daha fazla bilgi için lütfen bizimle iletişime geçin.

---

Bu proje, API güvenliği konusuna giriş yapmak ve temel güvenlik önlemlerini göstermek amacıyla hazırlanmıştır. Daha fazla bilgi için [FastAPI belgelerine](https://fastapi.tiangolo.com/) göz atabilirsiniz.
