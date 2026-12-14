# Infinix Note 12 2023 (X676C) ? LineageOS 24 / Android 17

Port awal ROM penuh MT6789 dan Lineage Recovery. Belum dikompilasi atau diuji boot.
Jangan flash. Layout Virtual A/B, ukuran partisi, AVB, dan profil HAL masih perlu
dicocokkan dengan firmware unit. Kunci AVB bawaan hanya untuk pengembangan.

## Sync dari direktori kerja kosong

```sh
repo init -u https://github.com/LineageOS/android.git -b lineage-24.0 --git-lfs
mkdir -p .repo/local_manifests
curl -fL https://raw.githubusercontent.com/nanangkurnim-svg/android_device_infinix_x676c/lineage-24.0/docs/local_manifest.xml -o .repo/local_manifests/x676c.xml
repo sync
```

Dua proyek prebuilt dan vendor di manifest masih berupa komentar. Siapkan lokal
dari rilis kernel X676C 6.18.32 dan hasil ekstraksi firmware yang diaudit.

```sh
tree=device/infinix/x676c
release=/mnt/g/X676C_Kernel618/RELEASE_x676c_6.18.32
mkdir -p "$tree-kernel"
cp -r "$release"/{Image.gz,x676c.dtb,dtbo.img,modules,modules.load} "$tree-kernel/"
python3 "$tree/recovery/check_modules.py" "$tree-kernel"
# Setelah audit, gunakan dump partisi yang telah diekstrak, bukan perangkat.
(cd "$tree" && ./extract-files.py /path/to/V1816-dump)
```

Header v4 menempatkan recovery di vendor_boot (64 MiB). Daftar awal
[recovery/modules.load](recovery/modules.load) memuat UFS, DRM, ILI7835,
USB MUSB dan RT9471. ft3519.ko ditambahkan bila tersedia, periksa ulang
dependensinya setelah CI. Modul lain masuk vendor_dlkm, autoload mengikuti
modules.load rilis setelah modul awal disaring. Jangan campur modul stok 5.10.

## Build setelah vendor/infinix/x676c tersedia

```sh
source build/envsetup.sh
breakfast x676c
m bootimage vendorbootimage dtboimage
brunch x676c
```

## Audit X676C-H891ZAaAbAc-S-OP-240912V1816-recovery.zip

- Verifikasi SHA-256, kelengkapan payload, DTB/DTBO, slot, super, fstab,
  enkripsi, rollback index dan ukuran hasil vendor_boot.
- Inventaris dan fixup V1027 hanya titik awal. Cocokkan proprietary-files.txt,
  proprietary-firmware.txt, ABI 32/64, dependensi ELF, VINTF, SELinux, kamera,
  audio, Mali, radio/IMS, Wi-Fi, biometrik, TEE, firmware sentuh dan termal.
- Validasi node V4L2, izin, firmware codec dan playback AVC/HEVC/VP9 Rubylight.
  Konfigurasi Codec2 belum membuktikan akselerasi ataupun dukungan encoding.

Basis [god-dark-z, 31ef338](https://github.com/god-dark-z/android_device_infinix_X676C/tree/31ef338ad08bbad355f2011ce1916159fbd29551).
[Codec2 MT6789, f8e88f6](https://github.com/iasnezhkov/android_device_ikko_mindone/tree/f8e88f6dfc22b1f1aef9c3f3de09961f708c0b48/codec2)
mengikuti lisensi dalam direktori codec2.
