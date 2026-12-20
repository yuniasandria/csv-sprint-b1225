# Fastest CSV Dedupe Sprint in Node

Entry teks adalah program Node satu-pass: header dipertahankan utuh, baris data dibandingkan whole-line lewat Set, duplikat exact dibuang keeping first occurrence dan urutan asli.
Satu trailing empty line diabaikan, output selalu diakhiri newline, input kosong menghasilkan output kosong tanpa crash.
