[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Maden091/log-timing/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Maden091/log-timing/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

# Log Timing Extractor

Program Python yang membaca teks log dari `stdin`, menjumlahkan semua nilai durasi berbentuk `took=<angka>ms` (mendukung angka desimal serta spasi opsional di sekitar `=` dan sebelum `ms`), lalu mencetak totalnya ke `stdout` sebagai angka bersih tanpa nol desimal berlebih.

Jika input kosong atau tidak ada kecocokan, output adalah `0`.

## Cara menjalankan

```bash
python3 main.py < log.txt
```

## Contoh

```bash
# Penjumlahan desimal yang menjadi bilangan bulat bersih
printf 'took=12.5ms took=10ms took=7.5ms\n' | python3 main.py
# 30

# Aritmetika desimal eksak (tanpa error floating point)
printf 'took=0.1ms took=0.2ms\n' | python3 main.py
# 0.3

# Spasi opsional di sekitar '=' dan sebelum 'ms', termasuk '.5ms'
printf 'took = 12.5 ms; took = .5ms\n' | python3 main.py
# 13

# Input kosong atau tanpa kecocokan
printf 'INFO ready\n' | python3 main.py
# 0
```
