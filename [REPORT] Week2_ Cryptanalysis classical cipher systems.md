---
title: '[REPORT] Week2: Cryptanalysis classical cipher systems'

---


# [REPORT] Week2: Cryptanalysis classical cipher systems
> *Các source code trong bài báo cáo từ các file: week01_mono_attacks.py, week01_poly_attacks.py, week01_mono.py, week01_poly.py*
## I. Cipher text 1:

> ◔◆●□⊟ ◕◇⊟ ◓⊟◍⊟∆◔⊟ ◐⊠ ◕◇⊟ ⊠◆◓◔◕ ●◐✦⊟◍, ◇∆◓◓✪ ◑◐◕◕⊟◓ ∆●⊞ ◕◇⊟ ◑◇◆◍◐◔◐◑◇⊟◓'◔ ◔◕◐●⊟, ◐● 26 ◉★●⊟ 1997, ◕◇⊟ ⊡◐◐○◔ ◇∆✦⊟ ⊠◐★●⊞ ◆◎◎⊟●◔⊟ ◑◐◑★◍∆◓◆◕✪ ∆●⊞ □◐◎◎⊟◓□◆∆◍ ◔★□□⊟◔◔ ✧◐◓◍⊞✧◆⊞⊟. ◕◇⊟✪ ◇∆✦⊟ ∆◕◕◓∆□◕⊟⊞ ∆ ✧◆⊞⊟ ∆⊞★◍◕ ∆★⊞◆⊟●□⊟ ∆◔ ✧⊟◍◍ ∆◔ ✪◐★●◈⊟◓ ◓⊟∆⊞⊟◓◔ ∆●⊞ ∆◓⊟ ✧◆⊞⊟◍✪ □◐●◔◆⊞⊟◓⊟⊞ □◐◓●⊟◓◔◕◐●⊟◔ ◐⊠ ◎◐⊞⊟◓● ◍◆◕⊟◓∆◕★◓⊟,[3][4] ◕◇◐★◈◇ ◕◇⊟ ⊡◐◐○◔ ◇∆✦⊟ ◓⊟□⊟◆✦⊟⊞ ◎◆✩⊟⊞ ◓⊟✦◆⊟✧◔ ⊠◓◐◎ □◓◆◕◆□◔ ∆●⊞ ◍◆◕⊟◓∆◓✪ ◔□◇◐◍∆◓◔. ∆◔ ◐⊠ ⊠⊟⊡◓★∆◓✪ 2023, ◕◇⊟ ⊡◐◐○◔ ◇∆✦⊟ ◔◐◍⊞ ◎◐◓⊟ ◕◇∆● 600 ◎◆◍◍◆◐● □◐◑◆⊟◔ ✧◐◓◍⊞✧◆⊞⊟, ◎∆○◆●◈ ◕◇⊟◎ ◕◇⊟ ⊡⊟◔◕-◔⊟◍◍◆●◈ ⊡◐◐○ ◔⊟◓◆⊟◔ ◆● ◇◆◔◕◐◓✪, ∆✦∆◆◍∆⊡◍⊟ ◆● ⊞◐✫⊟●◔ ◐⊠ ◍∆●◈★∆◈⊟◔. ◕◇⊟ ◍∆◔◕ ⊠◐★◓ ⊡◐◐○◔ ∆◍◍ ◔⊟◕ ◓⊟□◐◓⊞◔ ∆◔ ◕◇⊟ ⊠∆◔◕⊟◔◕-◔⊟◍◍◆●◈ ⊡◐◐○◔ ◆● ◇◆◔◕◐◓✪, ✧◆◕◇ ◕◇⊟ ⊠◆●∆◍ ◆●◔◕∆◍◎⊟●◕ ◔⊟◍◍◆●◈ ◓◐★◈◇◍✪ 2.7 ◎◆◍◍◆◐● □◐◑◆⊟◔ ◆● ◕◇⊟ ★●◆◕⊟⊞ ○◆●◈⊞◐◎ ∆●⊞ 8.3 ◎◆◍◍◆◐● □◐◑◆⊟◔ ◆● ◕◇⊟ ★●◆◕⊟⊞ ◔◕∆◕⊟◔ ✧◆◕◇◆● ◕✧⊟●◕✪-⊠◐★◓ ◇◐★◓◔ ◐⊠ ◆◕◔ ◓⊟◍⊟∆◔⊟. ◆◕ ◇◐◍⊞◔ ◕◇⊟ ◈★◆●●⊟◔◔ ✧◐◓◍⊞ ◓⊟□◐◓⊞ ⊠◐◓ ⊡⊟◔◕-◔⊟◍◍◆●◈ ⊡◐◐○ ◔⊟◓◆⊟◔ ⊠◐◓ □◇◆◍⊞◓⊟●.

- Chúng ta sẽ thay thế các kí hiệu bằng chữ cái từ A->Z để dễ thực hiện hơn:

| Ký hiệu | Chữ | Ký hiệu | Chữ | Ký hiệu | Chữ | Ký hiệu | Chữ | Ký hiệu | Chữ |
| ------- | --- | ------- | --- | ------- | --- | ------- | --- | ------- | --- |
| ◔       | A   | ◕       | F   | ◐       | K   | ⊞       | P   | ◎       | U   |
| ◆       | B   | ◇       | G   | ⊠       | L   | ◉       | Q   | ◈       | V   |
| ●       | C   | ◓       | H   | ✦       | M   | ★       | R   | ✩       | W   |
| □       | D   | ◍       | I   | ✪       | N   | ⊡       | S   | ✧       | X   |
| ⊟       | E   | ∆       | J   | ◑       | O   | ○       | T   | ✫     | Y


- Văn bản trở thành:
> ABCDE FGE HEIEJAE KL FGE LBHAF CKMEI, GJHHN OKFFEH JCP FGE OGBIKAKOGEH'A AFKCE, KC 26 QRCE 1997, FGE SKKTA GJME LKRCP BUUECAE OKORIJHBFN JCP DKUUEHDBJI ARDDEAA XKHIPXBPE. FGEN GJME JFFHJDFEP J XBPE JPRIF JRPBECDE JA XEII JA NKRCVEH HEJPEHA JCP JHE XBPEIN DKCABPEHEP DKHCEHAFKCEA KL UKPEHC IBFEHJFRHE,[3][4] FGKRVG FGE SKKTA GJME HEDEBMEP UBWEP HEMBEXA LHKU DHBFBDA JCP IBFEHJHN ADGKIJHA. JA KL LESHRJHN 2023, FGE SKKTA GJME AKIP UKHE FGJC 600 UBIIBKC DKOBEA XKHIPXBPE, UJTBCV FGEU FGE SEAF-AEIIBCV SKKT AEHBEA BC GBAFKHN, JMJBIJSIE BC PKYECA KL IJCVRJVEA. FGE IJAF LKRH SKKTA JII AEF HEDKHPA JA FGE LJAFEAF-AEIIBCV SKKTA BC GBAFKHN, XBFG FGE LBCJI BCAFJIUECF AEIIBCV HKRVGIN 2.7 UBIIBKC DKOBEA BC FGE RCBFEP TBCVPKU JCP 8.3 UBIIBKC DKOBEA BC FGE RCBFEP AFJFEA XBFGBC FXECFN-LKRH GKRHA KL BFA HEIEJAE. BF GKIPA FGE VRBCCEAA XKHIP HEDKHP LKH SEAF-AEIIBCV SKKT AEHBEA LKH DGBIPHEC.

- Khi chuyển thành chữ cái chúng ta phân tích tần suất xuất hiện dễ dàng hơn:

```python!
from collections import Counter
import string

def count_letters_sorted(text):
    text = text.lower()
    filtered = [ch for ch in text if ch in string.ascii_lowercase]
    counts = Counter(filtered)
    sorted_counts = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    for ch, cnt in sorted_counts:
        print(f"{ch}: {cnt}")

if __name__ == "__main__":
    text = input("Cipher text: ")
    count_letters_sorted(text)

```


Chúng ta có kết quả: 
| Kí tự   | Tần suất | Kí tự     | Tần suất |Kí tự     | Tần suất |
| ----- | -------- | ----- | -------- | ----- | -------- |
| **e** | 90       | **k** | 60       | **a** | 59       |
| **b** | 55       | **f** | 51       | **h** | 48       |
| **c** | 45       | **i** | 42       | **j** | 42       |
| **g** | 34       | **p** | 31       | **d** | 19       |
| **r** | 18       | **l** | 15       | **u** | 15       |
| **v** | 12       | **x** | 12       | **n** | 11       |
| **s** | 11       | **t** | 9        | **m** | 8        |
| **o** | 8        | **q** | 1        | **y** | 1    

- E có tần suất xuất hiện nhiều nhất -> có thể là E trong bảng chữ cái tiếng anh. Và bộ ba FGE xuất hiện khá nhiều lần.
- Ta giả sử FGE -> THE. Sau khi sửa mapping theo giả định trên:
```python!
mapping["F"] = "T"
mapping["G"] = "H"
```
ta được kết quả:
![image](https://hackmd.io/_uploads/Bkuw6g3oxl.png)

- Ta phan tích các cụm từ tiếng anh đã được giải mã ra gần sát các cụm từ thực tế:
    - Ở đoạn **KC 26 QRCE 1997** sau khi sửa mapping trở thành *TS 26 JUSE 1997* có thể là **ON 26 JUNE 1997** (?). Và **OGBIKAKOGEH'A** -> *KHOHTATKHEN'A* => **'A** có thể là **'S**
    -  **FGEN GJME** -> *THEY HRVE* -> **THEY HAVE**
    - **FXECFN-LKRH**  -> *TFESTY-MTUN* -> **TWENTY-...**
- Thử lại phần mapping với:
```python!
mapping["F"] = "T"
mapping["G"] = "H"
mapping["K"] = "O"
mapping["C"] = "N"
mapping["Q"] = "J"
mapping["A"] = "S"
mapping["R"] = "U"
mapping["X"] = "W"
mapping["N"] = "Y"
mapping["J"] = "A"
mapping["M"] = "V"
```
***- Kết quả:***
![image](https://hackmd.io/_uploads/Hkbqalhogx.png)

- Tiếp tục cách làm tương tự với các cụm từ khác:
    - **ABCDE** -> *SONCE* -> **SINCE**  
    ```
    mapping["B"] = "I"
    ```

    - JCP -> ANL -> AND?
    ```
    mapping["P"] = "D"
    ```
    - **JA XEII JA**-> AS WEHH AS -> **AS WELL AS**
    ```
    mapping["I"] = "L"
    ```
![image](https://hackmd.io/_uploads/By2o6x3jgl.png)


-  **JFFHJDFEP** -> ATTNACTED -> **ATTRACTED**
    ```
    mapping["H"] = "R"
    ```
***- Kết quả:***
![image](https://hackmd.io/_uploads/ByOlRxnjgg.png)

 - **GJHHN OKFFEH** -> *HARRY KOTTER* -> **HARRY POTTER**

    ```
    mapping["O"] = "P"
    ```
    - **FXECFN-LKRH** -> TWENTY-MOUR -> **TWENTY-FOUR**
    
    ```
    mapping["L"] = "F"
    ```

    - **UBIIBKC** -> WILLION -> **MILLION**
    ```
    mapping["U"] = "M"
    ```
***- Kết quả:***

![image](https://hackmd.io/_uploads/S1aCplhoxx.png)

- Tới đây đoạn văn bản đã gần có ý nghĩa hoàn chỉnh:
    - LESHRJHN -> FEPRUARY -> FEBRUARY
    - JMJBIJSIE -> AVAILAPLE -> AVAILABLE
    
    ```
    mapping["S"] = "B"
    ```
    - SEAF-AEIIBCV SKKT -> PEST-SELLING POOB -> BEST-SELLING BOOK
    ```
    mapping["T"] = "K"
    ```

    - PKYECA -> DOQENS -> DOZENS
    ```
    mapping["Y"] = "Z"
    ```

Kết quả cuối cùng sau khi giải mã:

>**Decrypted Text:**
> SINCE THE RELEASE OF THE FIRST NOVEL, HARRY POTTER AND THE PHILOSOPHER'S STONE, ON 26 JUNE 1997, THE BOOKS HAVE FOUND IMMENSE POPULARITY AND COMMERCIAL SUCCESS WORLDWIDE. THEY HAVE ATTRACTED A WIDE ADULT AUDIENCE AS WELL AS YOUNGER READERS AND ARE WIDELY CONSIDERED CORNERSTONES OF MODERN LITERATURE,[3][4] THOUGH THE BOOKS HAVE RECEIVED MIXED REVIEWS FROM CRITICS AND LITERARY SCHOLARS. AS OF FEBRUARY 2023, THE BOOKS HAVE SOLD MORE THAN 600 MILLION COPIES WORLDWIDE, MAKING THEM THE BEST-SELLING BOOK SERIES IN HISTORY, AVAILABLE IN DOZENS OF LANGUAGES. THE LAST FOUR BOOKS ALL SET RECORDS AS THE FASTEST-SELLING BOOKS IN HISTORY, WITH THE FINAL INSTALMENT SELLING ROUGHLY 2.7 MILLION COPIES IN THE UNITED KINGDOM AND 8.3 MILLION COPIES IN THE UNITED STATES WITHIN TWENTY-FOUR HOURS OF ITS RELEASE. IT HOLDS THE GUINNESS WORLD RECORD FOR BEST-SELLING BOOK SERIES FOR CHILDREN.

## II. Caesar Cipher:

- Mã Caesar chỉ có 26 trường hợp dịch chuyển vị trí để tạo cipher text. Vậy để giải mã thì chỉ cần brute-force 26 trường hợp để có plain text
-  Ta sẽ đưa các chữ cái trong mã về số thứ tự trong bảng chữ cái và lần lượt thử các trường hợp dời lui vị trí để có kết quả cho từng trường hợp

```python!
ALPHABET = string.ascii_uppercase
M = len(ALPHABET)
def caesar_bruteforce(cipher):
    results = []
    for shift in range(1, 26):
        pt = ''.join(
            ALPHABET[(ALPHABET.index(ch) - shift) % M] if ch in ALPHABET else ch
            for ch in cipher.upper()
        )
        results.append((shift, pt))
```

- Ví dụ với đoạn mã:
> ESP YZGPWD NSCZYTNWP ESP WTGPD ZQ L JZFYR HTKLCO, SLCCJ AZEEPC, LYO STD QCTPYOD, CZY HPLDWPJ LYO SPCXTZYP RCLYRPC, LWW ZQ HSZX LCP DEFOPYED LE SZRHLCED DNSZZW ZQ HTENSNCLQE LYO HTKLCOCJ.
- Ta có thể thấy sau khi chạy đoạn mã trên ta có thể thấy được 26 trường hợp đã giải mã và chỉ có tại trường hợp độ dời bằng 11 thì ta có được đoạn văn bản có ý nghĩa.
![image](https://hackmd.io/_uploads/S1ZdKoCsge.png)
![image](https://hackmd.io/_uploads/r1UotsRslx.png)

> THE NOVELS CHRONICLE THE LIVES OF A YOUNG WIZARD, HARRY POTTER, AND HIS FRIENDS, RON WEASLEY AND HERMIONE GRANGER, ALL OF WHOM ARE STUDENTS AT HOGWARTS SCHOOL OF WITCHCRAFT AND WIZARDRY.


## III. ROT13:

- ROT 13 là trường hợp đặc biệt của Caesar mà độ dời sẽ cố định bằng 13. Chính vì thể nên ta có thể dễ giải mã được ROT13:
    -  Vì bảng chữ cái (đối với tiếng Anh) chỉ có 26 chữ cái, khi ta áp dụng ROT13 hai lần kết quả sẽ trả về lại văn bản ban đầu.
    -  Ví dụ: "A" thành "N", "B" thành "O", và ngược lại. Khi đó "Hello" thành "Uryyb", dịch vị trí thêm 1 lần nữa với ROT13 ta có lại văn bản "Hello".

- Để giải mã ROT13 ta có thể dùng code của Caesar với shift = 13

```python!
ALPHABET = string.ascii_uppercase
M = len(ALPHABET)
def rot13(cipher):
    pt = ''.join(
        ALPHABET[(ALPHABET.index(ch) - 13) % M] if ch in ALPHABET else ch
        for ch in cipher.upper()
    )
    return pt
```


## IV. Atbash Cipher:
- Bảng chữ cái sẽ được đảo ngược: "A" ánh xạ sang "Z", "B" sang "Y".....
    - Bảng chữ cái thường: ABCDEFGHIJKLMNOPQRSTUVWXYZ
    - Bảng chữ cái mã hóa: ZYXWVUTSRQPONMLKJIHGFEDCBA
- Để giải mã Atbash ta sẽ áp dụng bảng ánh xạ như trên, ta có thấy vị trí của mỗi kí tự trong bảng chữ cái mã hóa bằng độ dài bảng chữ cái (với tiếng Anh là 26) trư vị trí của kí tự gốc tương ứng rồi trừ 1 (thứ tự sẽ là 0 1...25)
```python!
ALPHABET = string.ascii_uppercase
M = len(ALPHABET)
def Atbash(cipher):
    """Decode Atbash"""
    pt = ''.join(ALPHABET[M - (ALPHABET.index(ch) - 1) % M]
    if ch in ALPHABET else ch
        for ch in cipher.upper()
    )
    return pt
```

## V. Keyword Cipher:
- Xây dựng bảng chữ cái thay thế bằng cách đầu tiên viết một từ khóa (loại bỏ các chữ cái trùng lặp)
và sau đó thêm các chữ cái còn lại của bảng chữ cái theo thứ tự.

## VI. Affine Cipher:
- Mã Affine dùng công thức mã hóa: E(x)=(ax+b) mod  m, trong đó:
    - m là kích thước của bảng chữ cái ((26 với bảng chữ cái tiếng Anh).
    - a và b là hằng số làm khóa, a được chọn sao cho nó nguyên tố cùng nhau với m.
    - Ví dụ: Với a=5, b=8, m=26, "A" (x = 0) thành (5x0+8)mod26=8 tương ứng "I".
- Để giải mã cần tìm cặp đúng cặp (a,b) với a là nghịch đảo được modulo 26 -> nghĩa là gcd(a, 26) = 1 (giả sử dùng trong tiếng Anh)
=> Hàm giải mã: D(y) = a^-1 * (y - b) mod 26
- Mà với m = 26, các số nguyên từ 1 → 25 nguyên tố cùng nhau với 26 là:  `1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25`
 -> có **12** giá trị hợp lệ của **a** và **b** có **26** giá trị(1->25).
=> Tổng số trường hợp= 12 × 26 = 312
- Với số lượng này có thể brute-force:


```python!
def affine_bruteforce(cipher):
    results = []
    for a in range(1, M):
        if gcd(a, M) != 1:
            continue
        a_inv = pow(a, -1, M)
        for b in range(M):
            pt = ''.join(
                ALPHABET[(a_inv * (ALPHABET.index(ch) - b)) % M] if ch in ALPHABET else ch
                for ch in cipher.upper()
            )
            results.append(((a, b), pt))
    return results
```
- Ví dụ với đoạn mã: 
> Slazrcu ipc zrc nippwcpu nczoccv naxwcu ivx rcipzu. Pcqajwvm slazrcu oaelx ilua pcqajc uesr rwvxpivscu. Yae ivx W owll laocp aep nippwcpu za cisr azrcp wv zrc raly nizru, lwgc rao zrc oizcpu zriz zpwsglc ilavm aep hwvmcpu wvzcpzowvc ivx hlao zaoipx zrc hezepc.

![image](https://hackmd.io/_uploads/SJVB6O1hlx.png)
![image](https://hackmd.io/_uploads/HkFHp_ynxe.png)

- Ta có thể thấy được ở cặp a = 5, b=8 là có ý nghĩa:
> Clothes are the barriers between bodies and hearts. Removing clothes would also remove such hindrances. You and I will lower our barriers to each other in the holy baths, like how the waters that trickle along our fingers intertwine and flow toward the future.

## VII. Simple Substitution Cipher:
- Mã thay thế đơn giản này dùng hoán vị ngẫu nhiên của bảng chữ cái để thay thế mỗi chữ cái trong văn bản.
- Ta có thể giả mã này bằng cách phân tích tần suất vì Simple Substitution có 26! ≈ 4×10^26 khóa, quá lớn để brute-force toàn bộ.
- Ví dụ: Có thể phân tích như ở mục **I. Cipher text 1**

## VIII. Pigpen Cipher:
- Sử dụng một tập hợp các ký hiệu hình học để thay thế cho các chữ cái. Mỗi chữ cái tương ứng với một ký hiệu cụ thể được lấy từ một mẫu hình ảnh đơn giản.
- Ta chỉ cần nắm được bảng thay thế của Pigen thì có thể dễ dàng giải mã nó:
![image](https://hackmd.io/_uploads/rkciAdJngl.png)
- Với đoạn mã: ![image](https://hackmd.io/_uploads/HkDK1K1nge.png)
- Dựa trên bảng chữ cái được mã hóa ở trên ( >: t n: h,...) ta có thể giải mã được:
> That most beautiful melody once comforted my heart in the dark days.
## IX. Playfair Cipher: 
- Xem cặp ký tự (digram) trong vă bản gốc như một đơn vị và mã hóa mỗi cặp thành một cặp ký tự khác trong bản mã. Dựa trên việc sử dụng ma trận 5 × 5 gồm các chữ cái, được tạo ra từ một từ khóa.
- Điền các chữ cái của từ khóa (loại bỏ các chữ cái trùng lặp) từ trái sang phải và từ trên xuống dưới, sau đó điền phần còn lại của ma trận bằng các chữ cái còn lại theo thứ tự bảng chữ cái.
```python!
def build_playfair_square_from_key(key: str) -> List[str]:
    # Returns 25-char string (I/J merged as I)
    key = key.upper()
    seen = set()
    seq = []
    for ch in key:
        if ch == 'J': ch = 'I'
        if ch in ALPHABET and ch != 'J' and ch not in seen:
            seen.add(ch); seq.append(ch)
    for ch in ALPHABET:
        if ch == 'J': continue
        if ch not in seen:
            seen.add(ch); seq.append(ch)
    return ''.join(seq)

def playfair_prepare_pairs(text: str) -> List[Tuple[int,int]]:
    s = []
    for ch in text.upper():
        if ch in ALPHABET:
            s.append('I' if ch == 'J' else ch)
    # create digraphs with X padding rule
    pairs = []
    i = 0
    while i < len(s):
        a = s[i]
        b = s[i+1] if i+1 < len(s) else 'X'
        if a == b:
            pairs.append((IDX[a], IDX['X']))
            i += 1
        else:
            pairs.append((IDX[a], IDX[b]))
            i += 2
    if len(pairs) and len(pairs[-1]) != 2:
        pairs[-1] = (pairs[-1][0], IDX['X'])
    return pairs

def playfair_encrypt_with_square_pairs(pairs: List[Tuple[int,int]], square25: str, decrypt=False) -> str:
    # square25 is 25-length string; map char -> (r,c) on 5x5 with I/J merged
    pos = {}
    for i,ch in enumerate(square25):
        pos[ch] = (i//5, i%5)
    inv = [['']*5 for _ in range(5)]
    for ch,(r,c) in pos.items():
        inv[r][c] = ch
    out = []
    for a,b in pairs:
        ca = 'I' if ALPHABET[a]=='J' else ALPHABET[a]
        cb = 'I' if ALPHABET[b]=='J' else ALPHABET[b]
        r1,c1 = pos[ca]
        r2,c2 = pos[cb]
        if r1 == r2:
            if decrypt:
                out.append(inv[r1][(c1-1)%5])
                out.append(inv[r2][(c2-1)%5])
            else:
                out.append(inv[r1][(c1+1)%5])
                out.append(inv[r2][(c2+1)%5])
        elif c1 == c2:
            if decrypt:
                out.append(inv[(r1-1)%5][c1])
                out.append(inv[(r2-1)%5][c2])
            else:
                out.append(inv[(r1+1)%5][c1])
                out.append(inv[(r2+1)%5][c2])
        else:
            out.append(inv[r1][c2])
            out.append(inv[r2][c1])
    return ''.join(out)

def playfair_attack(cipher: str, iters: int = 4000, restarts: int = 10) -> Tuple[str, str, float]:
    pairs = playfair_prepare_pairs(cipher)
    best_score, best_sq = -1e9, None
    # random restarts with hill-climbing
    base_key = "KEYWORD"  # seed bias; not required
    for _ in range(restarts):
        sq = list(build_playfair_square_from_key(base_key))
        random.shuffle(sq)
        sq = ''.join(sq)
        curr_sq = sq
        curr_txt = playfair_encrypt_with_square_pairs(pairs, curr_sq, decrypt=True)
        curr_score = tetragram_score(curr_txt)
        improved = True
        steps = 0
        while improved and steps < iters:
            improved = False
            steps += 1
            a, b = random.sample(range(25), 2)
            cand = list(curr_sq)
            cand[a], cand[b] = cand[b], cand[a]
            cand = ''.join(cand)
            txt = playfair_encrypt_with_square_pairs(pairs, cand, decrypt=True)
            sc = tetragram_score(txt)
            if sc > curr_score:
                curr_sq, curr_score = cand, sc
                improved = True
        if curr_score > best_score:
            best_score, best_sq = curr_score, curr_sq
    plaintext = playfair_encrypt_with_square_pairs(pairs, best_sq, decrypt=True)
    return plaintext, best_sq, best_score
```
## X. Vigenere Cipher:
- Có thể thấy Vigenère là sự kết hợp xem kẽ nhiều phép mã hóa Caesar với các bước dịch khác nhau. Nhưng trong Vigenère thay vì dịch theo 1 số cố định như Caesar, ta sẽ sử dụng một bảng để làm phép dịch, và một chuỗi khóa gọi là key![image](https://hackmd.io/_uploads/B1kw4qJnge.png)
* **Mã hoá**: C_i = (P_i + K_j)mod M
* **Giải mã**: P_i = (C_i - K_j)mod M
    - P_i: ký tự plaintext (dưới dạng số)
    - C_i: ký tự ciphertext (dưới dạng số)
    - K_j: ký tự khóa (dưới dạng số)
    - M = 26 (tùy bảng chữ cái)
- Vì mã Vigenere phụ thuộc vào khóa, ta sẽ đoán khóa theo ý tưởng giải mã:
    - Kasiski Test -> tìm các khoảng cách giữa chuỗi lặp -> đề xuất độ dài khoá.
    - Friedman Test -> ước lượng độ dài khoá dựa trên chỉ số trùng hợp.
    - Gộp các độ dài khoá khả thi lại.
    - Với mỗi L khả thi:
        - Dùng vigenere_recover_key tìm khoá.
        - Giải mã ciphertext bằng khoá đó.
        - Đánh giá kết quả bằng chi_squared_score (so sánh tần suất với tiếng Anh chuẩn).

```python!

# Friedman / Kasiski for key length
def index_of_coincidence(text: str) -> float:
    s = only_letters(text)
    N = len(s)
    if N <= 1:
        return 0.0
    counts = Counter(s)
    num = sum(c*(c-1) for c in counts.values())
    den = N*(N-1)
    return num/den if den else 0.0

def friedman_estimate_keylen(text: str) -> float:
    # K_r (random) ≈ 0.0385, K_p (English) ≈ 0.065
    s = only_letters(text)
    N = len(s)
    if N < 2:
        return 1.0
    IC = index_of_coincidence(s)
    Kr, Kp = 0.0385, 0.065
    if IC - Kr <= 1e-9:
        return 1.0
    return (Kp - Kr) / (IC - Kr)

def kasiski_candidates(text: str, min_len: int = 3, max_len: int = 5, top: int = 5) -> List[int]:
    s = only_letters(text)
    distances = []
    for n in range(min_len, max_len+1):
        pos = defaultdict(list)
        for i in range(len(s)-n+1):
            g = s[i:i+n]
            pos[g].append(i)
        for g, idxs in pos.items():
            if len(idxs) >= 2:
                for i in range(len(idxs)-1):
                    distances.append(idxs[i+1] - idxs[i])
    # factor analysis
    factors = Counter()
    for d in distances:
        for f in range(2, 21):  # reasonable factor range
            if d % f == 0:
                factors[f] += 1
    return [k for k,_ in factors.most_common(top)] or [1]

def split_columns_by_len(indices: List[int], L: int) -> List[List[int]]:
    cols = [[] for _ in range(L)]
    for i, c in enumerate(indices):
        cols[i % L].append(c)
    return cols
def vigenere_recover_key(cipher: str, key_len: int) -> str:
    idx = to_indices(cipher)
    cols = split_columns_by_len(idx, key_len)
    key = []
    for col in cols:
        shift = caesar_best_shift(col)  # c - k -> p; best shift k gives English plaintext
        key.append(shift % 26)
    return from_indices(key)

def vigenere_decrypt(cipher: str, key: str) -> str:
    s = only_letters(cipher)
    key_idx = to_indices(key)
    out = []
    for i, c in enumerate(to_indices(s)):
        k = key_idx[i % len(key_idx)]
        out.append((c - k) % 26)
    return from_indices(out)

def vigenere_attack(cipher: str, max_keylen: int = 16) -> Tuple[str, str, int]:
    # Combine Kasiski + Friedman, then try candidates up to max_keylen
    cand_lens = list(dict.fromkeys(kasiski_candidates(cipher) + [round(friedman_estimate_keylen(cipher))]))
    cand_lens = [L for L in cand_lens if 1 <= L <= max_keylen]
    if not cand_lens:
        cand_lens = list(range(1, min(12, max_keylen)+1))
    best_plain, best_key, best_score = "", "", float('inf')
    for L in cand_lens:
        key = vigenere_recover_key(cipher, L)
        pt = vigenere_decrypt(cipher, key)
        sc = chi_squared_score(pt)
        if sc < best_score:
            best_plain, best_key, best_score = pt, key, sc
    return best_plain, best_key, len(best_key)
```
- Với đoạn mã:
> pfrwbbi scpmg c aci2 acnzbpr opu pxzvv eml rcw tyc loxv £50 ntk dgiqdg. hjrr'h £200 hth wmg t tcdgar ch 4. nc'kx uqk kxezkflh ht hict vvkcb eeoev fdewfrwh tjczjpuzg ngia 22yi fd qtuiret bbecssxr. dfmz gcy ngia xgk2fdewfrwh. ioebyvx vqcgstmu pmj vop kpjlh!
![image](https://hackmd.io/_uploads/H1jkdiyhgl.png)

> Estimated key length: 6
> Recovered key: CRYPTO
> Decryption:
> NOTHINGBEATSAJETHOLIDAYANDRIGHTNOWYOUCANSAVEPERPERSONTHATSOFFFORAFAMILYOFWEVEGOTMILLIONSOFFREECHILDPLACEHOLIDAYSAVAILABLEWITHKGOFBAGGAGEINCLUDEDBOOKNOWWITHJETHOLIDAYSPACKAGEHOLIDAYSYOUCANTRUST