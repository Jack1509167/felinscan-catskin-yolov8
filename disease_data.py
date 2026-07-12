# -*- coding: utf-8 -*-
"""
Data informasi penyakit kulit kucing yang dapat dideteksi oleh model.
Kelas mengikuti urutan label pada model best.pt (YOLOv8).
"""

DISEASES = {
    "demodicosis": {
        "label": "Demodicosis",
        "aka": "Kudis Demodex",
        "icon": "mite",
        "severity": "sedang",
        "description": (
            "Peradangan kulit yang disebabkan oleh perkembangbiakan tungau "
            "Demodex secara berlebihan pada folikel rambut kucing."
        ),
        "symptoms": [
            "Kerontokan bulu berpola bercak (patchy alopecia)",
            "Kulit menebal dan bersisik",
            "Kemerahan ringan hingga sedang",
            "Umumnya tidak terlalu gatal dibanding kudis lain",
        ],
        "care": [
            "Periksakan ke dokter hewan untuk kerokan kulit (skin scraping)",
            "Obat anti-parasit topikal atau oral sesuai resep dokter hewan",
            "Jaga kebersihan kandang dan alat tidur kucing",
        ],
    },
    "dermatitis": {
        "label": "Dermatitis",
        "aka": "Radang Kulit",
        "icon": "flame",
        "severity": "ringan-sedang",
        "description": (
            "Peradangan kulit umum yang bisa dipicu alergi, iritasi bahan kimia, "
            "kelembapan berlebih, atau infeksi sekunder."
        ),
        "symptoms": [
            "Kulit kemerahan dan meradang",
            "Gatal yang membuat kucing sering menjilat/menggaruk",
            "Kulit terasa hangat saat disentuh",
            "Kadang disertai luka lecet akibat garukan",
        ],
        "care": [
            "Identifikasi dan hindari pemicu (sabun, tanaman, debu, dll.)",
            "Kompres dingin untuk meredakan iritasi ringan",
            "Konsultasi dokter hewan bila tidak membaik dalam 2-3 hari",
        ],
    },
    "flea_allergy": {
        "label": "Alergi Kutu",
        "aka": "Flea Allergy Dermatitis",
        "icon": "flea",
        "severity": "sedang",
        "description": (
            "Reaksi alergi terhadap air liur kutu yang menyebabkan gatal hebat, "
            "sering muncul di area punggung bawah dan pangkal ekor."
        ),
        "symptoms": [
            "Gatal intens terutama di pangkal ekor dan punggung",
            "Bintik merah kecil (papula) berkelompok",
            "Bulu rontok akibat garukan/jilatan berlebihan",
            "Terlihat kutu atau kotoran kutu pada bulu",
        ],
        "care": [
            "Gunakan obat kutu (flea control) yang direkomendasikan dokter hewan",
            "Bersihkan seluruh area rumah dan tempat tidur kucing",
            "Obati semua hewan peliharaan di rumah secara bersamaan",
        ],
    },
    "fungus": {
        "label": "Infeksi Jamur",
        "aka": "Fungal Infection",
        "icon": "fungus",
        "severity": "sedang",
        "description": (
            "Infeksi jamur pada kulit yang tumbuh subur di lingkungan lembap "
            "dan dapat menyebar ke bagian tubuh lain maupun ke manusia."
        ),
        "symptoms": [
            "Bercak kulit kering dan bersisik",
            "Bulu rontok berbentuk lingkaran tidak beraturan",
            "Kulit tampak menebal atau berkerak",
            "Bau tidak sedap pada area yang terinfeksi",
        ],
        "care": [
            "Segera periksakan ke dokter hewan, bersifat menular (zoonosis)",
            "Obat anti-jamur topikal atau oral sesuai resep",
            "Isolasi sementara dari hewan/anak lain di rumah",
            "Cuci tangan setelah kontak dengan kucing yang terinfeksi",
        ],
    },
    "ringworm": {
        "label": "Kurap",
        "aka": "Ringworm / Dermatofitosis",
        "icon": "ring",
        "severity": "sedang-tinggi",
        "description": (
            "Infeksi jamur dermatofita yang sangat menular, membentuk lesi "
            "melingkar khas dan mudah menyebar ke hewan atau manusia lain."
        ),
        "symptoms": [
            "Lesi melingkar dengan tepi bersisik dan bagian tengah menyembuhkan",
            "Kerontokan bulu berbentuk cincin",
            "Kulit kemerahan dan sedikit terkelupas",
            "Dapat muncul di wajah, telinga, dan kaki",
        ],
        "care": [
            "Segera konsultasi dokter hewan, sangat menular",
            "Obat anti-jamur sistemik dan sampo khusus",
            "Disinfeksi lingkungan rumah secara menyeluruh",
            "Batasi kontak langsung sampai dinyatakan sembuh",
        ],
    },
    "scabies": {
        "label": "Skabies",
        "aka": "Kudis Sarcoptes/Notoedres",
        "icon": "scratch",
        "severity": "tinggi",
        "description": (
            "Infestasi tungau kudis yang sangat menular dan menyebabkan gatal "
            "ekstrem, umumnya dimulai dari area telinga dan wajah."
        ),
        "symptoms": [
            "Gatal sangat hebat dan terus-menerus",
            "Kerak tebal berwarna kekuningan, terutama di tepi telinga",
            "Kulit menebal dan berkerut",
            "Kerontokan bulu di area wajah dan telinga",
        ],
        "care": [
            "Segera bawa ke dokter hewan, kondisi ini sangat menular",
            "Obat anti-parasit sesuai resep dokter hewan",
            "Karantina dari hewan lain selama masa pengobatan",
            "Disinfeksi total kandang, sisir, dan perlengkapan kucing",
        ],
    },
}

# Urutan tampil pada halaman fitur/tentang
DISEASE_ORDER = [
    "demodicosis",
    "dermatitis",
    "flea_allergy",
    "fungus",
    "ringworm",
    "scabies",
]
