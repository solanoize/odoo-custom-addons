
# Modul Training Management Odoo

Ini adalah modul Odoo kustom sederhana yang dirancang untuk mengelola dan menjadwalkan kursus (courses) dan sesi (sessions) pelatihan. Modul ini juga mengintegrasikan fungsionalitas instruktur ke dalam model Kontak (Partner) bawaan Odoo.

## Struktur Model Data

Modul ini memperkenalkan dua model baru dan memodifikasi satu model bawaan.

### training.course (Model Baru)

Model ini digunakan untuk mendefinisikan data master kursus pelatihan.

### training.session (Model Baru)

Model ini digunakan untuk mendefinisikan jadwal atau sesi spesifik dari sebuah kursus.

### res.partner (Model Bawaan Dimodifikasi)

Model Kontak/Partner bawaan Odoo dimodifikasi untuk menambahkan peran instruktur.