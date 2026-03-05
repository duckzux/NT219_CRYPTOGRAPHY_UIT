# Week 06 – Student Handbook (Asymmetric Cryptography, P1)

> Bring this to class. Use the ☑ checkboxes and the lined sections to capture key ideas, derivations, and lab notes.

---

## 0) Session Overview

- **Theme:** Public‑key crypto foundations + RSA in practice
- **Focus:** Encryption (hybrid), Signatures, KEM/KAM, RSA math, secure padding, attacks & hardening
- **Outcomes (by the end you can…):**
  - ☑ explain how public/private keys are used for **confidentiality** and **authentication**
  - ☑ choose modern padding/modes (OAEP, PSS, AEAD) and avoid bad ones
  - ☑ perform **fast modular exponentiation** and reason about RSA parameters
  - ☑ identify common RSA attack surfaces and cite mitigations
  - ☑ run **OpenSSL** commands for RSA keygen, encrypt/decrypt, sign/verify

---

## 1) Key Ideas Cheatsheet

### 1.1 Public‑Key Building Blocks

- **KeyGen:** `(pk, sk)`
- **PKE (hybrid recommended):** `C1 = Enc(pk, K)`; `C2 = AEAD_Encrypt(K, nonce, AAD, m)`
- **Signature:** `σ = Sign(sk, m)`; verify with `pk`
- **KEM (Encaps/Decaps):** derive a shared **K** without sending plaintext keys
- **KAM/KA (e.g., X25519):** both sides derive **K** interactively

**Glossary (EN → VI):** public key = *khoá công khai*; secret/private key = *khoá bí mật*; AEAD = *mã hoá kèm xác thực*; KEM = *bao gói khoá*; KAM/KA = *thoả thuận khoá*.

### 1.2 RSA Essentials

- Modulus: `n = p · q` with strong random primes `p, q`
- Public exponent: `e = 65537` (standard)
- Private exponent: `d ≡ e⁻¹ (mod φ(n))`, where `φ(n) = (p−1)(q−1)`
- **Do not** use raw RSA; use **OAEP** (encryption) or **PSS** (signature)

### 1.3 Modes & Padding (Quick Rules)

- ❌ ECB; ❌ "raw RSA"; ❌ PKCS#1 v1.5 for new systems
- ✅ AEAD (e.g., **AES‑GCM**, **EAX**, **ChaCha20‑Poly1305**)
- If CBC/CTR are unavoidable → **Encrypt‑then‑MAC**, random IV/nonce, **uniform errors**

---

## 2) Worked Math You’ll Reuse

### 2.1 Fast Modular Exponentiation (Square‑and‑Multiply)

**Goal:** compute `a^b mod n` efficiently.

**Pseudo‑code**
```
Input: a, b, n (b ≥ 0)
res := 1
x := a mod n
while b > 0:
  if (b & 1) == 1: res := (res * x) mod n
  x := (x * x) mod n
  b := b >> 1
return res
```
**Example:** `7^560 mod 561 = 1` (561 is Carmichael; λ(561)=80; 560 = 7·80)

**My notes / practice:**
- a = __________  b = __________  n = __________  → result = __________
- Observations: ______________________________________________________

### 2.2 RSA Derivations (space to practice)

- Pick small demo primes: `p = _____`, `q = _____` → `n = _____`, `φ(n) = _____`
- Choose `e = 65537` (or small for demo): `e = _____` ; compute `d ≡ e⁻¹ (mod φ(n)) = _____`
- Test: `m = _____` → `c = m^e mod n = _____` ; `m' = c^d mod n = _____` (expect `m' = m`)

---

## 3) RSA Security – What Can Go Wrong?

### 3.1 Attack Families

- **Factoring/Math:** shared primes (batch GCD), small‑d (Wiener/Boneh‑Durfee), Coppersmith (partial info)
- **Padding/CCA:** Bleichenbacher (PKCS#1 v1.5), Manger (OAEP mis‑checks)
- **Side‑channels:** timing (Kocher), cache, power/EM
- **Faults:** CRT glitch (Bellcore)

### 3.2 Practical Defenses (Checklist)

- ☐ Key size ≥ 2048 (better 3072)
- ☐ `e = 65537` ; independent strong primes; reject too‑close primes
- ☐ OAEP for encryption; PSS for signatures; **no custom padding**
- ☐ Constant‑time big‑int; **blinding** on decrypt/sign
- ☐ CRT with verification (`m^e mod n == c` before returning)
- ☐ Uniform error messages (no oracles)
- ☐ Scan for shared primes; rotate keys; hardware‑backed keys when possible

**Note:** Plan for post‑quantum transition (hybrid KEM + AEAD for key establishment).

---

## 4) OpenSSL Lab – Minimal, Safe Commands

> Use OpenSSL 3.x; prefer `pkeyutl` (not deprecated `rsautl`). Files are PEM.

### 4.1 Keygen & Inspect

```
# Private key (PKCS#8), 3072‑bit
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out rsa_priv.pem
# Public key (SPKI)
openssl rsa -in rsa_priv.pem -pubout -out rsa_pub.pem
# Inspect / sanity checks
openssl pkey -in rsa_priv.pem -text -noout
openssl rsa  -in rsa_priv.pem -check -noout
```

### 4.2 Encrypt / Decrypt (OAEP‑SHA256)

```
echo -n "hello RSA OAEP" > msg.bin
# Encrypt with PUBLIC key
openssl pkeyutl -encrypt -pubin -inkey rsa_pub.pem \
  -pkeyopt rsa_padding_mode:oaep \
  -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 \
  -in msg.bin -out c.bin
# Decrypt with PRIVATE key
openssl pkeyutl -decrypt -inkey rsa_priv.pem \
  -pkeyopt rsa_padding_mode:oaep \
  -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 \
  -in c.bin -out plain.bin
```

### 4.3 Sign / Verify (PSS‑SHA256)

```
# Sign
openssl pkeyutl -sign -inkey rsa_priv.pem \
  -pkeyopt rsa_padding_mode:pss -pkeyopt rsa_pss_saltlen:digest \
  -digest sha256 -in msg.bin -out sig.bin
# Verify
openssl pkeyutl -verify -pubin -inkey rsa_pub.pem \
  -pkeyopt rsa_padding_mode:pss -pkeyopt rsa_pss_saltlen:digest \
  -digest sha256 -in msg.bin -sigfile sig.bin
```

**My lab notes:** ______________________________________________________

---

## 5) Application Patterns & Diagrams

### 5.1 Secure Communication (Hybrid PKE)

1) Receiver publishes `pk_B`  → Sender samples random **K**
2) `C1 = Enc(pk_B, K)` ; `C2 = AEAD_Encrypt(K, nonce, AAD, m)`
3) Send `(C1, nonce, AAD, C2)` ; Receiver recovers `K` with `sk_B`, then AEAD‑decrypts

**Why hybrid?** RSA handles a tiny random key once; **AEAD** handles data fast & safely.

### 5.2 Authentication (Digital Signatures)

- Signer computes `σ = Sign(sk, m)` ; anyone verifies with `pk`.
- Integrity + origin (no secrecy). Prefer **RSA‑PSS**.

### 5.3 Establishing a Shared Secret

- **KEM:** `(C, K) = Encaps(pk)` ; receiver `K = Decaps(sk, C)`
- **KAM/KA:** both parties derive `K` from exchanged public values (e.g., X25519)

**Use AEAD with K to protect data.**

---

## 6) Oracle Pitfalls (CBC & RSA)

- **CBC padding oracle (demo):** different error messages or timing leak padding validity → attacker recovers plaintext **without key** block‑by‑block.
- **RSA decryption oracles:** non‑uniform error paths (PKCS#1 v1.5) → Bleichenbacher/Manger.

**Rule:** Always return **uniform errors**, parse in **constant time**, and **authenticate ciphertexts** (AEAD or EtM).

**My takeaways:** ______________________________________________________

---

## 7) Quick Self‑Check (tick as you go)

- ☑ I can perform fast modular exponentiation
- ☑ I can explain OAEP vs PSS in one sentence each
- ☑ I know why `e=65537` is recommended
- ☑ I can name two side‑channel defenses for RSA decryption
- ☑ I can run OpenSSL RSA keygen + OAEP + PSS successfully

---

## 8) Space for Questions & Answers

- Q1: _________________________________________________________________
- Q2: _________________________________________________________________
- Q3: _________________________________________________________________

---

## 9) Further Reading (optional)

- PKCS#1 v2.2 (OAEP, PSS)
- Kocher (1996) timing; Boneh–Durfee; Bleichenbacher (1998); Manger (2001)
- NIST SP 800‑56 (KEM/KA guidance), TLS 1.3 (X25519, AEAD)

---

### Instructor use

- Print double‑sided; students add examples during modexp/RSA derivations and OpenSSL lab.

