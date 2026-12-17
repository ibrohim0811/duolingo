# 🐍 Python 20 ta masala

Python o'rganuvchilar uchun 20 ta masala to'plami:

- **1–10** — oddiy Python asoslari (sikl, shart, satr, funksiya)
- **11–20** — LeetCode'ning **Easy** darajadagi masalalari (nomi va raqami ko'rsatilgan)

Har bir masala uchun funksiya nomi, shart va misollar berilgan. Avval o'zingiz yechib ko'ring, keyin `yechimlar.py` faylidagi javob bilan solishtiring.

## Qanday ishlatiladi

```bash
# Yechimlarni tekshirish (barcha testlar o'tishi kerak)
python yechimlar.py
```

Barcha testlar o'tsa, oxirida `✅ Barcha 20 ta masala to'g'ri ishladi!` chiqadi.

Mashq qilish uchun `yechimlar.py` nusxasini oling, funksiya ichini bo'shatib (`pass`), o'zingiz yozing va testlarni qayta ishga tushiring.

## Mundarija

| # | Masala | Daraja | Mavzu |
|---|--------|--------|-------|
| 1 | Salomlashish | Asos | satr |
| 2 | Juft yoki toq | Asos | shart |
| 3 | Ro'yxat yig'indisi | Asos | sikl |
| 4 | Faktorial | Asos | sikl |
| 5 | Satrni teskari qilish | Asos | satr |
| 6 | Palindrom so'z | Asos | satr |
| 7 | 1 dan n gacha yig'indi | Asos | sikl |
| 8 | Unli harflar soni | Asos | satr, sikl |
| 9 | FizzBuzz | Asos | shart, sikl |
| 10 | Tub son | Asos | sikl, matematika |
| 11 | Two Sum (LC 1) | Easy | lug'at |
| 12 | Palindrome Number (LC 9) | Easy | matematika |
| 13 | Roman to Integer (LC 13) | Easy | lug'at, satr |
| 14 | Valid Parentheses (LC 20) | Easy | stack |
| 15 | Remove Duplicates (LC 26) | Easy | ikki ko'rsatkich |
| 16 | Best Time to Buy and Sell Stock (LC 121) | Easy | massiv |
| 17 | Valid Anagram (LC 242) | Easy | lug'at, satr |
| 18 | Single Number (LC 136) | Easy | bit operatsiyalar |
| 19 | Contains Duplicate (LC 217) | Easy | set |
| 20 | Missing Number (LC 268) | Easy | matematika |

---

## 🟢 Asoslar (1–10)

### 1. Salomlashish
`salom(ism)` funksiyasi ismni qabul qilib, salomlashuv matnini qaytarsin.

```
salom("Ali")   -> "Salom, Ali!"
salom("Vali")  -> "Salom, Vali!"
```

### 2. Juft yoki toq
`juft_yoki_toq(n)` butun son juft bo'lsa `"juft"`, toq bo'lsa `"toq"` qaytarsin.

```
juft_yoki_toq(4)  -> "juft"
juft_yoki_toq(7)  -> "toq"
```

### 3. Ro'yxat yig'indisi
`royxat_yigindisi(sonlar)` ro'yxatdagi barcha sonlar yig'indisini qaytarsin (`sum()` ishlatmasdan, sikl bilan).

```
royxat_yigindisi([1, 2, 3, 4])  -> 10
royxat_yigindisi([])            -> 0
```

### 4. Faktorial
`faktorial(n)` — `n!` ni hisoblasin. `0! = 1`.

```
faktorial(5)  -> 120
faktorial(0)  -> 1
```

### 5. Satrni teskari qilish
`teskari(s)` satrni teskari tartibda qaytarsin.

```
teskari("python")  -> "nohtyp"
teskari("")        -> ""
```

### 6. Palindrom so'z
`palindrommi(s)` so'z oldidan ham orqasidan ham bir xil o'qilsa `True`, aks holda `False` qaytarsin. Katta-kichik harf farqi hisobga olinmasin.

```
palindrommi("Level")   -> True
palindrommi("python")  -> False
```

### 7. 1 dan n gacha yig'indi
`yigindi_n(n)` — `1 + 2 + ... + n` yig'indisini qaytarsin.

```
yigindi_n(10)  -> 55
yigindi_n(1)   -> 1
```

### 8. Unli harflar soni
`unlilar_soni(s)` satrdagi inglizcha unli harflar (`a, e, i, o, u`) sonini qaytarsin.

```
unlilar_soni("Hello World")  -> 3
unlilar_soni("rhythm")       -> 0
```

### 9. FizzBuzz
`fizzbuzz(n)` — 1 dan `n` gacha ro'yxat qaytarsin:
- 3 ga bo'linsa `"Fizz"`
- 5 ga bo'linsa `"Buzz"`
- ikkalasiga bo'linsa `"FizzBuzz"`
- aks holda sonning o'zi (satr ko'rinishida)

```
fizzbuzz(5)  -> ["1", "2", "Fizz", "4", "Buzz"]
```

### 10. Tub son
`tub_mi(n)` son tub bo'lsa `True` qaytarsin (tub son — faqat 1 ga va o'ziga bo'linadigan, 1 dan katta son).

```
tub_mi(7)   -> True
tub_mi(12)  -> False
tub_mi(1)   -> False
```

---

## 🟡 LeetCode Easy (11–20)

### 11. Two Sum — [LeetCode 1](https://leetcode.com/problems/two-sum/)
`two_sum(nums, target)` — yig'indisi `target` ga teng bo'lgan ikki sonning indekslarini qaytarsin. Har bir kirishda aynan bitta javob bor va bir elementni ikki marta ishlatib bo'lmaydi.

```
two_sum([2, 7, 11, 15], 9)  -> [0, 1]
two_sum([3, 2, 4], 6)       -> [1, 2]
```
💡 *Maslahat: lug'at (dict) bilan bitta o'tishda yechish mumkin.*

### 12. Palindrome Number — [LeetCode 9](https://leetcode.com/problems/palindrome-number/)
`is_palindrome(x)` butun son palindrom bo'lsa `True` qaytarsin. Manfiy sonlar palindrom emas.

```
is_palindrome(121)   -> True
is_palindrome(-121)  -> False
is_palindrome(10)    -> False
```

### 13. Roman to Integer — [LeetCode 13](https://leetcode.com/problems/roman-to-integer/)
`roman_to_int(s)` rim raqamini butun songa aylantirsin.
Qiymatlar: `I=1, V=5, X=10, L=50, C=100, D=500, M=1000`. Kichik raqam kattaning oldida kelsa ayiriladi (`IV = 4`, `IX = 9`).

```
roman_to_int("III")      -> 3
roman_to_int("LVIII")    -> 58
roman_to_int("MCMXCIV")  -> 1994
```

### 14. Valid Parentheses — [LeetCode 20](https://leetcode.com/problems/valid-parentheses/)
`is_valid(s)` — `()`, `[]`, `{}` qavslaridan iborat satr to'g'ri ochilib-yopilganmi, tekshirsin.

```
is_valid("()[]{}")  -> True
is_valid("(]")      -> False
is_valid("([)]")    -> False
```
💡 *Maslahat: stack (ro'yxat) ishlating.*

### 15. Remove Duplicates from Sorted Array — [LeetCode 26](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
`remove_duplicates(nums)` — **saralangan** ro'yxatdagi takrorlarni ro'yxatning o'zida (in-place) olib tashlab, noyob elementlar sonini `k` qaytarsin. Ro'yxatning birinchi `k` ta elementi noyob qiymatlar bo'lishi kerak.

```
nums = [1, 1, 2]
remove_duplicates(nums)  -> 2     # nums[:2] == [1, 2]

nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
remove_duplicates(nums)  -> 5     # nums[:5] == [0, 1, 2, 3, 4]
```

### 16. Best Time to Buy and Sell Stock — [LeetCode 121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
`max_profit(prices)` — `prices[i]` i-kundagi narx. Bir kun sotib olib, keyingi kunlardan birida sotib, eng katta foydani toping. Foyda bo'lmasa `0`.

```
max_profit([7, 1, 5, 3, 6, 4])  -> 5   # 1 da olib, 6 da sotish
max_profit([7, 6, 4, 3, 1])     -> 0
```

### 17. Valid Anagram — [LeetCode 242](https://leetcode.com/problems/valid-anagram/)
`is_anagram(s, t)` — `t` satri `s` harflarini qayta joylashtirib hosil qilingan bo'lsa `True` qaytarsin.

```
is_anagram("anagram", "nagaram")  -> True
is_anagram("rat", "car")          -> False
```

### 18. Single Number — [LeetCode 136](https://leetcode.com/problems/single-number/)
`single_number(nums)` — har bir element ikki martadan uchraydi, faqat bittasi bir marta. Shu yagona elementni toping.

```
single_number([2, 2, 1])        -> 1
single_number([4, 1, 2, 1, 2])  -> 4
```
💡 *Maslahat: XOR (`^`) operatori: `a ^ a = 0`, `a ^ 0 = a`.*

### 19. Contains Duplicate — [LeetCode 217](https://leetcode.com/problems/contains-duplicate/)
`contains_duplicate(nums)` — ro'yxatda kamida bitta element ikki marta uchrasa `True` qaytarsin.

```
contains_duplicate([1, 2, 3, 1])  -> True
contains_duplicate([1, 2, 3, 4])  -> False
```

### 20. Missing Number — [LeetCode 268](https://leetcode.com/problems/missing-number/)
`missing_number(nums)` — `[0, n]` oralig'idagi `n` ta turli son berilgan. Ro'yxatda yo'q sonni toping.

```
missing_number([3, 0, 1])                    -> 2
missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1])  -> 8
```
💡 *Maslahat: `0 + 1 + ... + n` yig'indisidan ro'yxat yig'indisini ayiring.*

---

## 📚 Keyingi qadamlar

- Har bir masalani turli usulda yeching (masalan, 3-masalani `sum()` bilan ham).
- Vaqt murakkabligini (`O(n)`, `O(n²)`) o'ylab ko'ring.
- [LeetCode](https://leetcode.com/problemset/?difficulty=EASY) da boshqa Easy masalalarni sinab ko'ring.

Omad! 🚀