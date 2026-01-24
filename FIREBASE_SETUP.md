# 🔥 Panduan Setup Firebase

## Langkah 1: Buat Project Firebase

1. Buka [Firebase Console](https://console.firebase.google.com/)
2. Klik **"Create a project"** atau **"Add project"**
3. Masukkan nama project: `obesity-prediction`
4. (Opsional) Disable Google Analytics jika tidak diperlukan
5. Klik **"Create project"**

## Langkah 2: Buat Firestore Database

1. Di sidebar kiri, klik **"Build"** → **"Firestore Database"**
2. Klik **"Create database"**
3. Pilih **"Start in test mode"** (untuk development)
4. Pilih lokasi server: `asia-southeast1` (Singapore) atau `asia-southeast2` (Jakarta)
5. Klik **"Enable"**

## Langkah 3: Download Service Account Key

1. Klik ⚙️ **Settings** (ikon gear) → **"Project settings"**
2. Pilih tab **"Service accounts"**
3. Scroll ke bawah, klik **"Generate new private key"**
4. Klik **"Generate key"**
5. File JSON akan terdownload
6. **RENAME** file tersebut menjadi `firebase-key.json`
7. **PINDAHKAN** file ke folder project ini:
   ```
   tugasMachinelearanig/
   ├── app.py
   ├── firebase-key.json  ← TARUH DI SINI
   ├── ...
   ```

## Langkah 4: Jalankan Aplikasi

```bash
python app.py
```

## Langkah 5: Test Firebase

1. Buka aplikasi di browser: `http://localhost:5000`
2. Lakukan prediksi
3. Data akan tersimpan otomatis ke Firebase
4. Cek di halaman **"Riwayat"** → klik tombol **"☁️ Firebase Cloud"**
5. Atau cek langsung di Firebase Console → Firestore Database

---

## ⚠️ PENTING: Security Rules untuk Production

Setelah selesai development, ubah Firestore rules:

1. Di Firebase Console → Firestore Database → **Rules**
2. Ganti rules menjadi:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Hanya bisa read/write jika authenticated (untuk production)
    match /predictions/{document} {
      allow read, write: if request.auth != null;
    }
  }
}
```

Atau jika tetap ingin public access (tidak recommended untuk production):

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /predictions/{document} {
      allow read, write: if true;
    }
  }
}
```

---

## 📊 Struktur Data di Firestore

```
predictions (collection)
└── {auto-generated-id} (document)
    ├── input_data: {
    │   ├── Age: 25
    │   ├── Gender: "Male"
    │   ├── Height: 1.75
    │   ├── Weight: 70
    │   ├── ... (data lainnya)
    │   }
    ├── prediction: "Normal_Weight"
    └── timestamp: January 24, 2026 at 10:30:00 AM
```

---

## ❓ Troubleshooting

### Error: "Could not find firebase-key.json"
- Pastikan file `firebase-key.json` ada di folder yang sama dengan `app.py`
- Pastikan nama file persis: `firebase-key.json`

### Error: "Permission denied"
- Pastikan Firestore rules dalam mode **test mode**
- Atau update rules sesuai panduan di atas

### Error: "No module named 'firebase_admin'"
- Install ulang: `pip install firebase-admin`
