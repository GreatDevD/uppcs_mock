# UPPCS Mock Tests

Ye ek mock test website hai jo GitHub Pages par chalti hai. Har test ek `.txt` file hai jo `tests/` folder mein rehti hai.

## Ek baar ka setup (lagbhag 5 minute)

1. GitHub par naya **public** repository banao, jaise `uppcs-mock`.
2. Is folder ki saari files upload karo: `index.html`, `README.md` aur `tests/` folder.
3. Repo mein **Settings → Pages** kholo. Source mein **Deploy from a branch** chuno, branch `main`, folder `/ (root)` chuno, phir **Save** dabao.
4. 1–2 minute baad site is pate par khulegi: `https://<aapka-username>.github.io/uppcs-mock/`

Yahi link wife ko bhej do. Phone par browser ke menu se **Add to Home Screen** karne par app jaisa icon ban jayega.

## Roz naya test kaise daalein

`tests/` folder mein **Add file → Create new file** karo. File ka naam is tarah rakho:

| Test | File ka naam |
|---|---|
| Daily subject test | `2026-12-19_polity-1.txt` |
| Weekly full mock | `2026-12-20_full-mock-01.txt` |

- Naam ki shuruaat **date** se karo, taaki list mein naya test sabse upar aaye.
- Full mock ke naam mein **full** ya **mock** zaroor likho, tabhi wo 100 wale target mein gina jayega.

Commit karne ke 1–2 minute baad test site par dikhne lagega. Kisi ek test ka seedha link bhi bhej sakte ho:
`https://<username>.github.io/uppcs-mock/?t=2026-12-19_polity-1.txt`

## Question format

```
Title: Polity – Daily Test 1
Kind: subject
Time: 20

Q: Consider the following statements:
1. ...
2. ...
Which of the statements given above is/are correct?
A) 1 only
B) 2 only
C) Both 1 and 2
D) Neither 1 nor 2
Ans: C
Sub: Polity
Exp: Yahan explanation. Ye kai lines mein bhi ho sakti hai.

Q: Given below are two statements:
Assertion (A): ...
Reason (R): ...
Ans: A
Sub: Economy

Q: Match List-I with List-II:
List-I | List-II
A. ... | 1. ...
B. ... | 2. ...
C. ... | 3. ...
D. ... | 4. ...
A) A-1, B-2, C-3, D-4
B) ...
C) ...
D) ...
Ans: B
Sub: History
```

**File ke upar (sab optional):**
- `Title:` test ka naam
- `Kind:` `full` ya `subject`
- `Time:` minutes mein. Na likho to 150 sawal = 120 minute ke hisaab se apne aap set hoga.
- `Marks:` default 1.33
- `Negative:` default 0.333, yaani ek-tihai

**Har sawal ke niyam:**
- Har sawal `Q:` se shuru hoga.
- Options `A)` `B)` `C)` `D)` se likho.
- `Ans:` mein sahi option ka letter likho.
- `Sub:` mein inmein se ek likho: Polity, History, Geography, Environment, Science, Economy, CA, Schemes, UP, IR, CSAT.
- `Exp:` hamesha sabse aakhir mein aayega.
- **Match** ki table ke liye har row mein `|` lagao.
- **Assertion–Reason** ke options likhne ki zaroorat nahi, standard 4 options apne aap aa jaate hain.
- Format (statements, A-R, match, chronology) site khud pehchaan leti hai. Galat pehchaane to `Type: statements`, `Type: AR`, `Type: match` ya `Type: chronology` likh do.
- Chronology aur statements ke items `1.` `2.` `3.` se likho, `A.` `B.` se nahi. Warna wo options samjhe jayenge.
- Hindi mein bhi likh sakte ho, sab waise hi dikhega.

## Score aur tracking kahan save hota hai

Score, history aur graph wife ke phone ke browser mein save hote hain. Har test ke baad **"WhatsApp par result bhejo"** button hai, jisse wo aapko result bhej degi. Home par **Backup** ka option bhi hai.

Dhyan rahe: repo public hai, to `.txt` file kholkar koi bhi answers dekh sakta hai.
