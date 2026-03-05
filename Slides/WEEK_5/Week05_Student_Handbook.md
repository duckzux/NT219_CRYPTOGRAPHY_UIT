
# NT219 — Week 5 Student Handbook: Modern Symmetric Ciphers (P2) — 2025 Update

> **Purpose.** This handbook is a compact, note‑friendly companion to the Week 5 lecture slides. It follows the slide order, highlights the exam‑relevant definitions & formulas, and includes blank “note pads”, quick checks, and lab sheets you can complete during delivery.  
> **Source deck:** Week05_slides.pdf (updated for 2025).

---

## 0) How to Use This Handbook (2 min)

- ✅ **Before class:** skim headings; print or annotate digitally.
- ✍️ **During class:** fill the “Note pad” bullets; star anything you must revisit.
- 🧪 **After class:** complete the “Quick checks” and at least one Lab task.

---

## 1) AES Overview (Slides 3–5)

**AES (Rijndael).** Block = 128 bits; keys = 128/192/256; rounds = 10/12/14.  
Round = SubBytes → ShiftRows → MixColumns → AddRoundKey (last round omits MixColumns).

### State model
- 4×4 bytes = 128‑bit state.
- Byte arithmetic over \(GF(2^8) = \mathbb{F}_2[x]/\langle x^8+x^4+x^3+x+1\rangle\) (0x11B).

### Note pad
- • ______________________________________________
- • ______________________________________________
- • ______________________________________________

**Quick check.** Why is AES an SPN (not Feistel)? What does that buy us for diffusion?

---

## 2) SubBytes (Slides 6–12)

**Forward S‑box construction (recall).**
1. Map input byte $\(a\)$ to polynomial; compute multiplicative inverse $\(b=a^{-1}\) in \(GF(2^8)\) (define \(b=0\) if \(a=0\)).$  
2. Apply affine map $\(c = A\cdot b \oplus d\), \(d=0x63\). Output \(S(a)=c\)$.

**Inverse S‑box.**
- Undo affine: $\(b = A^{-1}\cdot (c \oplus d)\), then \(a = b^{-1}\)$.

**Properties.** Low differential uniformity (max 4), high non‑linearity, no fixed points/linear structures.

### Worked example (from slide)
- \(a=0x53 \Rightarrow b=0xCA \Rightarrow c=0xED.\)

### Note pad
- • ______________________________________________
- • ______________________________________________


**Quick check.** Show that affine layer is byte‑wise linear over \(\mathbb{F}_2\).

---

## 3) ShiftRows (Slides 13–14)

- Row 0: 0 shift; Row 1: 1‑byte left rotate; Row 2: 2; Row 3: 3.  
- Inverse: right rotates.

**Impact.** Moves bytes across columns so MixColumns can mix independent S‑box outputs (activates more S‑boxes per round).

### Note pad
- • ______________________________________________
- • ______________________________________________

---

## 4) MixColumns (Slides 15–16)

**Forward matrix over \(GF(2^8)\).**
\[
\begin{bmatrix}2&3&1&1\\1&2&3&1\\1&1&2&3\\3&1&1&2\end{bmatrix}
\]

**Byte arithmetic (no `xtime`).**
- Let \( \mathrm{sh}_1(u) = (u \ll 1)\bmod 256\).  
- Define \( \rho(u) = \begin{cases}
\mathrm{sh}_1(u), & \text{MSB}(u)=0\\
\mathrm{sh}_1(u)\oplus 0x1B, & \text{MSB}(u)=1
\end{cases} \) which computes \((x\cdot u)\bmod (x^8+x^4+x^3+x+1)\).
- Then \(\{02\}\odot b = \rho(b),\quad \{03\}\odot b = \rho(b)\oplus b.\)

**Full multiply of two bytes \(a\odot b\).**
\[
a\odot b = \bigoplus_{i=0}^7 b_i \cdot \rho^{(i)}(a), \quad b=\sum b_i 2^i.
\]

**Worked (one column).** \([d4,bf,5d,30]^T \mapsto [04,66,81,e5]^T\).

### Note pad
- • ______________________________________________
- • ______________________________________________

**Quick check.** Why does AES MixColumns have branch number 5 (MDS)?

---

## 5) AddRoundKey & Key Schedule (Slides 17–19)

- **AddRoundKey.** XOR state with round key (self‑inverse).
- **Schedule:** expand 128/192/256‑bit key into 44/52/60 words.
  - `RotWord`, `SubWord`, \(Rcon[i]\) where \(Rcon = \{02^{i-1},00,00,00\}\).

**Takeaway.** Round keys differ per round; prevents slide/symmetry structures.

### Note pad
- • ______________________________________________
- • ______________________________________________

**Quick check.** Why does AES‑256 include an extra `SubWord` condition at \(i \equiv 4 \pmod{8}\)?

---

## 6) Modes of Operation (Slides 20–31)

### Taxonomy
- **Legacy confidentiality:** ECB, CBC, CFB, OFB, CTR (teaching/compat only).
- **AEAD:** GCM/GMAC, CCM, **GCM‑SIV** (nonce‑misuse‑resistant).  
- **Storage:** XTS‑AES (no integrity).  
- **FPE:** FF1/FF3‑1 for constrained domains.

### Nonce/IV rules (critical)
- **GCM:** unique 96‑bit nonces per key (reuse is catastrophic—GHASH & keystream reuse).  
- **CTR/OFB:** disjoint counters per key.  
- **CCM:** unique nonces.  
- **SIV:** tolerates nonce reuse but still separate keys/domains.

### Protocol reality (2025)
- **TLS 1.3:** AEAD‑only (AES‑GCM, ChaCha20‑Poly1305).  
- SSH/QUIC/IPsec/WireGuard: AEAD everywhere.  
- Storage: XTS‑AES + separate integrity if needed.

### GHASH (for GCM)
- Field \(GF(2^{128})\), poly \(x^{128}+x^7+x^2+x+1\). Table/Karatsuba optimizations.

### Note pad
- • ______________________________________________
- • ______________________________________________

**Quick check.** Why is GCM‑SIV deterministic and what threat model does it address?

---

## 7) Implementation Guidance & Labs (Slides 32–33)

**Do:**
- Use battle‑tested libraries (OpenSSL 3.x, libsodium, Go, Rust crates).  
- Enforce unique nonces; fail‑closed on tag check.  
- Use constant‑time implementations (AES‑NI/ARMv8 Crypto).

**Don’t:**
- Roll your own MAC‑then‑Encrypt/EtM compositions without proofs.  
- Reuse key+nonce across processes.

**Lab A (AES‑256‑GCM, OpenSSL).**
1) `openssl rand -out key.bin 32` and `nonce.bin 12`  
2) `openssl enc -aes-256-gcm -K $(xxd -p key.bin) -iv $(xxd -p nonce.bin) -in msg.txt -out ct.bin -aad meta.bin -tag tag.bin`  
3) Flip a ciphertext bit → decryption must fail.

**Lab B (ChaCha20‑Poly1305).** Repeat and compare ARM vs x86 AES‑NI.

### Note pad
- • ______________________________________________
- • ______________________________________________

---

## 8) AES Cryptanalysis (Slides 38–45)

### 8.1 Why AES resists classical attacks
- S‑box nonlinearity & low differential uniformity.  
- Diffusion: many active S‑boxes (Square/integral resistance).  
- SPN structure; key schedule avoids simple symmetry.

### 8.2 Best single‑key results (academic)
- Biclique key‑recovery: ~\(2^{126.1}\)/\(2^{189.7}\)/\(2^{254.4}\) (AES‑128/192/256). No practicality.

### 8.3 Reduced‑round landscape
- Integral/Square, impossible differential, boomerang, MITM, algebraic (SAT/Gröbner)—effective only below full rounds.

### 8.4 Related‑key (schedule notes)
- AES‑256 schedule is structurally weaker; known theoretical related‑key breaks assume strong oracles—not exposed in standard protocols. Use KDFs & domain separation.

### 8.5 Side‑channels (realistic threat)
- **Timing/cache:** avoid table lookups; prefer AES‑NI/ARMv8 or masked/bit‑sliced code.  
- **Power/EM (DPA/CPA):** masking, shuffling, hiding, hardened S‑box logic.  
- **µarch:** constant‑time discipline; fences if required.

### 8.6 Fault attacks (DFA)
- Late‑round single/few‑byte faults + differentials → key bytes.  
- **Mitigate:** redundancy/infective, parity, sensors; **always** authenticate (AEAD).

### Note pad
- • ______________________________________________
- • ______________________________________________

**Quick check.** Why does AEAD tag verification before output mitigate fault oracles?

---

## 9) Datasets for AES ML/DL (Slide 44)

| Name | Platform | Leakage/Masking | #Traces | Notes |
|---|---|---|---:|---|
| ASCAD | STM32 | Unmasked & masked | 50k–200k | HW labels; profiling split |
| ASCADf | STM32 | Masked + desync | 50k–200k | Needs resync/DTW or CNN invariance |
| DPAContest v4 | SASEBO‑GII (FPGA) | Unmasked | ~100k+ | Public reference |
| CHES CTF | Various | Mostly unmasked | 10k–100k | Mixed quality |
| ChipWhisperer CW308 | STM32F3/AVR | Unmasked/simple masks | user | Reproducible lab |
| AES_RD / AES_HD | FPGA/MCU | Random delay / HD | 50k+ | Lower SNR; robustness tests |

**Pipeline hints.**
- Labels: HW\((S(p_i\oplus k))\) @ SubBytes‑out; choose byte \(i\).  
- Preproc: alignment (CPA peak, DTW), band‑pass, downsample, Z‑score; desync augmentation.  
- Models: CNN1D → ResNet1D → Transformer1D; baselines NB/SVM/LR.  
- Metrics: Guessing Entropy (GE), Success Rate (SR), key‑rank vs #traces.  
- Splits: strict profiling/validation/attack; avoid overlap.

### Note pad
- • ______________________________________________
- • ______________________________________________

---

## 10) Quick Reference

- **Field:** \(GF(2^8)\), poly \(x^8+x^4+x^3+x+1\) (0x11B).  
- **\(\oplus\):** XOR; **\(\odot\):** field multiplication.  
- **\(\rho(u)\):** multiply‑by‑\(x\) with modular reduction.  
- **MixColumns constants:** \(\{01,02,03\}\) (inv: \(\{09,0B,0D,0E\}\)).  
- **GCM field:** \(GF(2^{128})\), poly \(x^{128}+x^{7}+x^{2}+x+1\).  
- **Nonce hygiene:** GCM 96‑bit unique per key; SIV handles reuse.

---

## 11) Practice Set

1) Compute \(\{03\}\odot b\) for \(b\in\{0x57,0x87\}\). Show steps via \(\rho(\cdot)\).  
2) Prove the MixColumns matrix is MDS (branch number 5) using the determinant over \(GF(2^8)\) or active‑S‑box argument.  
3) Derive GHASH tag for two 128‑bit blocks and given \(H\); show modulo reduction.  
4) Explain why biclique attacks do not threaten deployed AES despite sub‑exhaustive exponents.

---

## 12) Personal Notes (blank)

- • ______________________________________________
- • ______________________________________________
- • ______________________________________________
- • ______________________________________________

---

**End.** Bring this handbook to the lab; complete the quick checks before the next lecture.
