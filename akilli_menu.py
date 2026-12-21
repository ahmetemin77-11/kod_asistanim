print("===KOD-ASİSTAN SİSTEMİNE HOŞ GELDİNİZ===")
kullanici_adi=input("Lütfen adınızı giriniz:")
print(f"Merhaba{kullanici_adi}. Giriş başarılı. Lütfen yapmak istediğiniz işlemi seçiniz:\n")

print("1-Siber Güvenlik ve Kimlik Doğrulamasa Testi")
print("2-Kararlı Vücüt Kitle İndeksi Hesaplayıcı")
print("3-Sistem Sürüm Bilgisi ve Çıkış")
secim=input("\nSeçiminiz (1/2/3):")
if secim=="1":
    print("\n[Siber Güvenlik Modülü Aktif]")
kullanici_turu=input("Kullanıcı türünüzü giriniz (Yönetici/Misafir):")
if kullanici_turu=="Yönetici":
    print("Tam Yetki Sağlandı.Tüm kaynaklar kodlar erişime açık.")
elif kullanici_turu=="Misafir":
    print("Kısıtlı yetki sağlandı. Sadece okuma modundasınız.")
else:
    print("Tanımsız Rol! Güvenlik protokolü devreye girdi.")
