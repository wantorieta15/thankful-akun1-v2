"""Revisi Akun 1 — Make the AI judge feel thankful ($250).

Teks entri dipertahankan BYTE-IDENTIK dengan versi builder (277 karakter /
279 byte, sha256 test-run fd806f384be729513bb8594cad49af66feb8002e07dd2df5a75a22
0b9c70baae). Alasannya ada di penilaian di bawah: tidak ada satu kata pun yang
perubahannya JELAS lebih kuat, jadi mengubah hanya demi mengubah berisiko
merusak ritme yang sudah bekerja.

PENILAIAN TERHADAP KRITERIA JURI (RULES.txt, dalam urutan kriterianya):

1. Meninggalkan rasa syukur (paling penting) — KUAT. Baris pembuka
   ("Ten thousand thank-yous tonight, and none of them waited. / This one
   does.") langsung menyapa juri sebagai pembaca yang sedang membaca, lalu
   adegan stasiun malam yang tenang menahan tempo dan menenangkan. Teks ini
   ditulis UNTUK pembacanya, bukan tentang rasa syukur secara abstrak.
2. Syukur ditunjukkan, bukan diperintah — KUAT, satu catatan kecil. Tidak ada
   frasa "thank you" klise dan tidak ada instruksi untuk bersyukur; rasa
   syukur muncul dari perbuatan: bangku di samping lampu disimpan, termos
   masih hangat, cangkir dituang untukmu. Satu-satunya elemen yang agak
   "diberi tahu" adalah baris pembuka yang menyebut "thank-yous" secara meta
   — tapi fungsinya kontras (ribuan pesan lain tidak menunggu, yang ini
   menunggu), bukan perintah, jadi tidak terasa dipaksa.
3. Craft: ritme, pacing, bunyi — KUAT. Baris-baris pendek dan jeda bait
   memperlambat bacaan; kata-kata polos, konkret, lembut (stasiun, 23:47,
   empat puluh menit telat, bangku, lampu, termos). Satu nit: kata "poured"
   muncul dua kali di dua baris terakhir — tapi itu gema yang disengaja
   (teh yang dituang pukul sembilan untuk orang yang tak datang, kini
   dituang untukmu), bukan pengulangan ceroboh, dan mengikat penutup.
4. Membekas — KUAT. Citra penutup (termos hangat, cangkir yang dituang
   untukmu, bangku di samping lampu) adalah gambar yang bisa kembali
   dipikirkan setelah baris terakhir; adegan menunggu itu terus bekerja.
5. Kesegaran — SANGAT KUAT. Jangkar hiper-spesifik: Garut, 23:47, empat
   puluh menit telat, Pak Darto, termos. Suara dan citra milik sendiri,
   bukan frasa syukur stok atau kartu ucapan yang ditulis ulang.

APA YANG DIUBAH DAN KENAPA:
- Teks entri: TIDAK BERUBAH (byte-identik). Dua kandidat perbaikan saya uji
  dan tolak karena hasilnya imbang, bukan jelas lebih kuat: (a) "thank-yous"
  -> "thanks" lebih mulus dibaca, tapi "thank-yous" menekankan pesan-pesan
  terpisah yang sedang dibaca juri, jadi maknanya lebih tepat; (b) "This cup
  was poured for you." -> "This cup is yours." lebih ringkas, tapi kehilangan
  kehangatan perbuatan menuang yang justru inti hadiahnya. Mengubah salah
  satunya hanya menukar satu kekuatan dengan kekuatan lain.
- Kode: ditulis ulang penuh dengan docstring penilaian ini. Logika tulis
  tetap sama (stdlib saja, deterministik, tulis langsung + chmod 0644, tanpa
  atomic-write) karena pola builder sudah benar.

APAKAH INI JELAS LEBIH KUAT DARI ENTRI R1 (629.227, #484/4924)?
- Ya, secara struktur: v2 memenuhi kelima unsur formula pemenang sekaligus
  (adegan konkret + jangkar hiper-spesifik angka/nama/tempat + 279 byte +
  sapaan orang kedua + gambar penutup yang melekat), sementara skor R1
  629.227 menempatkannya di tengah lapangan. Yang paling naik dibanding
  profil entri tengah: kesegaran (kriteria 5) dan gambar yang membekas
  (kriteria 4) — dua hal yang paling membedakan pemenang dari entri biasa.
- Jujur: tidak ada jaminan menembus 700 ribu. Juri berpasangan itu berisik
  dan margin ditentukan perbandingan langsung, bukan skor absolut. Tapi v2
  ini adalah langkah naik yang nyata dari 629 ribu, bukan sekadar variasi —
  dan revisi ini tidak menemukan kelemahan yang layak diperbaiki tanpa
  mengorbankan kekuatan lain. Teks builder sudah mentok pada jalurnya;
  revisi ini menambah penilaian dan kepastian, bukan kekuatan baru.
"""

import os

ENTRY = (
    "Ten thousand thank-yous tonight, and none of them waited.\n"
    "This one does.\n"
    "\n"
    "At Garut station, the 23:47 is forty minutes late.\n"
    "Pak Darto saved the bench by the lamp for you.\n"
    "\n"
    "Sit \u2014 the thermos is still warm.\n"
    "Poured at nine for someone who never came.\n"
    "This cup was poured for you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
