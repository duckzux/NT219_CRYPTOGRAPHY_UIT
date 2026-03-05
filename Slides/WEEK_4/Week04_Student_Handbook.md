# NT219 — Week 4 Student Handbook: Modern Symmetric Ciphers

*(Lecture companion for in-class note‑taking and quick revision)*

> Course: **NT219 — Cryptography** • Week 4  
> Lecturer: **PhD. Ngoc‑Tu Nguyen** • Email: <tunn@uit.edu.vn>  
> Date: September 28, 2025

---

## How to use this handbook

- **📝 Notes lines**: fill during lecture.  
- **⚠️ Pitfalls**: common mistakes to avoid.  
- **✅ Quick checks**: 20–30s self‑tests.  
- **💡 Intuition**: mental models.  
- **🔎 Slides**: indicates the slide(s) from the lecture deck this section summarizes (approx).

> This handbook is derived from your Week 4 slide deck and keeps the same structure: *Foundations → Classical Ciphers & Cryptanalysis → Stream Ciphers → Block Ciphers → Feistel → DES → Design Principles → AES preview*.

---

## 1) Foundations  *(Slides 3–4)*

**What is Cryptography?** Cryptology = Cryptography + Cryptanalysis.  
**Security Properties**: Confidentiality, Integrity, Authentication, Non‑repudiation (Accountability), Availability, Privacy.

**Primitives (Grouped)**

- **Encryption (Confidentiality)**: Symmetric (AES, ChaCha20), Asymmetric (RSA, ECC, CRYSTALS‑KYBER).  
- **Integrity & Authentication**: Hash (SHA‑2, SHA‑3), MAC (HMAC, CMAC).  
- **Authentication & Non‑repudiation**: Digital signatures (RSA, ECDSA, Dilithium), Certificates (PKI).  
- **Key Establishment**: DH, ECDH, KEMs.

📝 *Your notes:*

---

## 2) Classical Ciphers & Cryptanalysis  *(Slides 5–14)*

### 2.1 Classical cipher families

- **Substitution**: monoalphabetic (Caesar, simple substitution), polyalphabetic (Vigen\`ere), **polygraphic** (Hill, Playfair).  
- **Transposition**: same symbols, permuted positions (Rail fence, Columnar).

💡 **Key idea**: Substitution changes *symbols*; transposition changes *positions*.

### 2.2 Statistical techniques (monoalphabetic focus)  *(Slide 6)*

Let total count \(N=\sum_i f_i\), empirical \(q_i=f_i/N\), language freq. \(p_i\) (English).  

- **Index of Coincidence (IoC)**  
  \[
    \mathrm{IoC}=\frac{\sum_i f_i(f_i-1)}{N(N-1)},\quad
    \mathrm{IoC}*{\text{EN}}\approx 0.066,\ \mathrm{IoC}*{\text{rand}}=\tfrac{1}{26}\approx 0.0385.
  \]  
  **Heuristic**: \(\approx 0.06\Rightarrow\) monoalphabetic; \(\approx 0.04\Rightarrow\) long‑key polyalphabetic.
- **Friedman key‑length estimate (Vigen\`ere)**  
  \[
    \hat{k}\approx \frac{0.0265N}{(0.065-\mathrm{IoC})+N(\mathrm{IoC}-0.0385)}.
  \]
- **Shift (Caesar) recovery — \(\chi^2\) or correlation**
  \[
    \chi^2(s)=\sum_i \frac{(q^{(s)}_i - p_i)^2}{p_i},\quad
    c(s)=\sum_i q^{(s)}_i\,p_i.
  \]
  Pick \(s^\*\!=\arg\min_s \chi^2(s)\) or \(\arg\max_s c(s)\).

✅ **Quick check**: If \(N=1000\) and \(\mathrm{IoC}=0.039\), likely monoalphabetic or Vigen\`ere? **Ans**: likely Vigen\`ere (long‑key).

### 2.3 Polyalphabetic (Vigen\`ere)  *(Slide 7)*

- **Kasiski**: find repeated substrings → GCD of gaps → key length.  
- **Friedman**: use IoC to estimate key length.  
- **Then**: split into columns and solve Caesar per column; crib‑dragging accelerates.

### 2.4 Polygraphic (Hill)  *(Slide 8)*

- \(C = KP \bmod 26\). With \(n\) pairs \((P,C)\), solve \(K = CP^{-1} \bmod 26\).  
- **Condition**: \(\gcd((\det P \bmod 26), 26)=1\).

### 2.5 Transposition  *(Slide 9)*

- Guess key length → reconstruct columns/rails → score with n‑grams.

### 2.6 Heuristics & workflow  *(Slides 10–12)*

- Heuristics: hill‑climbing, simulated annealing, genetic algorithms; fitness via n‑grams, dictionary, cribs.  
- **Workflow**: classify (IoC, frequency) → monoalphabetic/poly‑alpha/polygraphic/transposition pipelines.  
- **Complexities**: 26! (monoalphabetic) is huge but statistical; Vigen\`ere reduces to \(k\) Caesars; Hill: linear algebra; transposition: factorial but prunable.

⚠️ **Pitfalls**

- Forgetting the Hill invertibility test \(\gcd((\det P \bmod 26), 26)=1\).  
- Assuming high IoC always monoalphabetic without checking *text length* \(N\).

📝 *Your notes:*

---

## 3) Stream Ciphers  *(Slides 15–18)*

**Model**: bit/byte keystream; \(C=P\oplus \mathrm{KS}\). Key + nonce/IV → keystream generator.

### 3.1 ChaCha20 rounds  *(Slides 16–17)*

- 1 **double‑round** = Column round + Diagonal round (quarter‑rounds on state tuples).  
- **Quarter‑round** on \((a,b,c,d)\) (write with mod \(2^{32}\) + rotate left ROTL):
  \[
  \begin{aligned}
  a&=(a+b)\bmod 2^{32},& d&=\mathrm{ROTL}*{16}(d\oplus a),\\
  c&=(c+d)\bmod 2^{32},& b&=\mathrm{ROTL}*{12}(b\oplus c),\\
  a&=(a+b)\bmod 2^{32},& d&=\mathrm{ROTL}*{8}(d\oplus a),\\
  c&=(c+d)\bmod 2^{32},& b&=\mathrm{ROTL}*{7}(b\oplus c).
  \end{aligned}
  \]

### 3.2 Pitfalls & attacks  *(Slide 18)*

- **Keystream reuse** (two‑time pad) ⇒ \(C_1\oplus C_2=P_1\oplus P_2\).  
- **Weak PRG design** ⇒ state recovery; **nonce/IV** misuse ⇒ collisions/replay.  
- **Attack themes**: state‑recovery, distinguishing, correlation, algebraic, side‑channel.

✅ **Quick check**: Why is nonce reuse fatal in CTR/ChaCha20? **Ans**: identical keystream reused across messages.

📝 *Your notes:*

---

## 4) Block Ciphers  *(Slides 19–21)*

- Map fixed‑size blocks (64/128‑bit).  
- **Stream vs Block**: stream = low latency, byte‑granular; block = modes (ECB, CBC, CTR, GCM, …), AEAD options.
- **Substitution tables**: monoalphabetic vs S‑box.  
  **Q:** How many substitutions for an \(n\)-bit block? **A:** \((2^n)!\).

⚠️ **Pitfall**: ECB leaks patterns; prefer AEAD (e.g., AES‑GCM) for integrity + confidentiality.

📝 *Your notes:*

---

## 5) Feistel Ciphers  *(Slides 22–26)*

- **Intuition**: alternate substitutions & permutations; implement *confusion* & *diffusion* (Shannon).  
- **Feistel (n rounds)** on \(M=L_0\|R_0\):
  \[
  L_i=R_{i-1},\quad R_i=L_{i-1}\oplus F(R_{i-1},K_i).
  \]
  Ciphertext \(C=L_{n+1}\|R_{n+1}\) with \(L_{n+1}=R_n, R_{n+1}=L_n\).  
  **Decryption**: same structure, reverse subkeys.

💡 **Why Feistel?** Invertible regardless of \(F\); clean security/performance trade‑offs by increasing rounds.

✅ **Quick check**: Show decryption works by swapping roles & reversing keys.

📝 *Your notes:*

---

## 6) DES — Data Encryption Standard  *(Slides 27–35)*

### 6.1 Overview  *(Slide 27)*

- 64‑bit block; 56‑bit key (64 incl. parity); 16‑round Feistel.

### 6.2 Encryption outline  *(Slide 28)*

- IP → rounds per Feistel → swap → IP\(^{-1}\).

### 6.3 Round function \(F\)  *(Slide 29)*

\[
F(R,K)=P\big(S(\mathrm{EP}(R)\oplus K)\big).
\]  

- EP: \(32\to48\) expansion; 8 S‑boxes (6→4 bits) ⇒ 32 bits; final permutation \(P\).

### 6.4 Expansion table & S‑box lookup  *(Slides 30–31)*

- **Expansion \(E\)** duplicates boundary bits in each 4‑bit chunk (8 groups).  
- **S‑box lookup**: row \(=b_1b_6\) (2 bits), column \(=b_2b_3b_4b_5\) (4 bits) ⇒ 4‑bit output.

### 6.5 Key schedule  *(Slide 32)*

- Remove parity → split 28/28 → round shifts \(z(i)\) → compress to 48‑bit subkeys.  
- **Shift pattern** given in the table (1/2 per round).

### 6.6 Is DES still secure?  *(Slides 33–35)*

- **Key space**: \(2^{56}\approx 7.2\times10^{16}\).  
- **Brute force**: 1997 (months), 1998 EFF Deep Crack (days), 1999 with distributed.net (~22h).  
- **Classical attacks**:
  - **Differential** (Biham–Shamir): \(\approx 2^{47}\) chosen‑PT; \(\approx 2^{37}\) time.  
  - **Linear** (Matsui): \(\approx 2^{43}\) known‑PT.  
  - **Davies–Murphy** (improved): \(\approx 2^{50}\) KP / \(\approx 2^{45}\) CP.  
- **Double‑DES (2DES)**: meet‑in‑the‑middle \(\approx 2^{57}\) time, \(\approx 2^{56}\) memory; motivates 3DES.  
- **Complementation**: If \(E_K(P)=C\) then \(E_{\overline{K}}(\overline{P})=\overline{C}\) (affects exhaustive search under CP).  
- **Status**: DES obsolete; use AES or (legacy) 3DES per NIST transition guidance.

📝 *Your notes:*

---

## 7) Block Cipher Design Principles  *(Slides 36–37)*

- **Rounds** \(\uparrow\) ⇒ security \(\uparrow\) (beyond best‑known attacks).  
- **Round function** criteria: **SAC** (Strict Avalanche), **BIC** (Bit Independence).  
- **Key schedule**: resist subkey relations; **implementation**: fast and analyzable; strong **avalanche** overall.

📝 *Your notes:*

---

## 8) AES (Preview)  *(Slides 38–39)*

- 128‑bit block; key sizes 128/192/256.  
- Substitution–permutation network (not Feistel).  
- Next: SubBytes, ShiftRows, MixColumns, Key schedule; AEAD modes (e.g., GCM).

📝 *Your notes:*

---

## Quick Reference (cheat‑sheet)

### Frequencies (English letters)

*(Fill during class or from your reference table)*

- A–Z: …

### Common formulas

- **IoC**
  \(\displaystyle \mathrm{IoC}=\frac{\sum_i f_i(f_i-1)}{N(N-1)}\)
- **Friedman estimate**
  \(\displaystyle \hat{k}\approx \frac{0.0265N}{(0.065-\mathrm{IoC})+N(\mathrm{IoC}-0.0385)}\)
- **Caesar scoring**
  \(\displaystyle \chi^2(s)=\sum_i \frac{(q^{(s)}_i-p_i)^2}{p_i}\),\quad
  \(\displaystyle c(s)=\sum_i q^{(s)}_i p_i\)

### Do/Don’t

- ✅ Use **unique nonces**; ✅ prefer **AEAD** (AES‑GCM, ChaCha20‑Poly1305).  
- ❌ Don’t reuse keystreams; ❌ don’t use ECB for privacy.

---

## Practice prompts (for your notes)

- Compute IoC for a ciphertext of length \(N=500\); infer likely family.  
- Run Kasiski on a Vigen\`ere sample; confirm with Friedman.  
- Solve a Hill‑2 cipher; verify invertibility condition.  
- Implement ChaCha20 quarter‑round; test rotations.  
- Trace DES \(F\)-function on a toy input; perform one round manually.

---

## Glossary

- **AEAD**: Authenticated Encryption with Associated Data.  
- **Avalanche effect**: flip one input bit ⇒ many output bits flip.  
- **Confusion/Diffusion**: obscure key relation / spread statistics.  
- **Keystream**: pseudo‑random stream XORed with plaintext.  
- **S‑box**: substitution box (nonlinear mapping).

---

*End of handbook • Good luck!*
