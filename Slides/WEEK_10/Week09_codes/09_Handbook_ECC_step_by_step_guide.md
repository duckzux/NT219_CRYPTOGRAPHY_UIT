# Elliptic Curve Cryptography (ECC) — Step-by-Step with OpenSSL

We assume **OpenSSL ≥ 3.0** (e.g. OpenSSL 3.1.7) and use both:

- **Classical Weierstrass curve**: `prime256v1` (NIST P‑256)
- **Modern key types via `genpkey -algorithm`**: `EC` (with `prime256v1`) and `X25519`

For Windows `cmd`, line continuation uses `^`.  
For Linux/macOS (bash), use `\` instead.
Use `Markdown All in One` extension for math

---

- [Elliptic Curve Cryptography (ECC) — Step-by-Step with OpenSSL](#elliptic-curve-cryptography-ecc--step-by-step-with-openssl)
  - [0. Quick Setup \& Checks](#0-quick-setup--checks)
    - [0.1 Select the OpenSSL You Want](#01-select-the-openssl-you-want)
    - [0.2 Create a Working Directory](#02-create-a-working-directory)
  - [1. Curve Parameters \& Algorithms](#1-curve-parameters--algorithms)
    - [1.1 List Classical EC Curves \& Modern Algorithms](#11-list-classical-ec-curves--modern-algorithms)
    - [1.2 Show Parameters of `prime256v1` (No Keys Yet)](#12-show-parameters-of-prime256v1-no-keys-yet)
    - [1.3 Export \& Re‑Load Curve Parameters (Classical EC)](#13-export--reload-curve-parameters-classical-ec)
    - [1.4 Private \& Public Keys — Concept + Two OpenSSL Styles](#14-private--public-keys--concept--two-openssl-styles)
      - [1.4.1 Classical EC: `ecparam` + `ec` (P‑256)](#141-classical-ec-ecparam--ec-p256)
      - [1.4.2 Modern EVP: `genpkey -algorithm EC` (P‑256)](#142-modern-evp-genpkey--algorithm-ec-p256)
  - [2. ECDHE — Ephemeral Diffie–Hellman on ECC (P‑256)](#2-ecdhe--ephemeral-diffiehellman-on-ecc-p256)
    - [2.1 Generate Ephemeral Keys (Client)](#21-generate-ephemeral-keys-client)
      - [Option A – Classical EC](#option-a--classical-ec)
      - [Option B – `genpkey -algorithm EC`](#option-b--genpkey--algorithm-ec)
    - [2.2 Generate Ephemeral Keys (Server)](#22-generate-ephemeral-keys-server)
      - [Option A – Classical EC](#option-a--classical-ec-1)
      - [Option B – `genpkey -algorithm EC`](#option-b--genpkey--algorithm-ec-1)
    - [2.3 Conceptual Flow (Client ↔ Server)](#23-conceptual-flow-client--server)
    - [2.4 Compute Shared Secret with `pkeyutl`](#24-compute-shared-secret-with-pkeyutl)
      - [2.4.1 Client → compute shared secret](#241-client--compute-shared-secret)
      - [2.4.2 Server → compute shared secret](#242-server--compute-shared-secret)
    - [2.5 Verify Shared Secret Equality](#25-verify-shared-secret-equality)
    - [2.6 From Shared Secret to Symmetric Key (HKDF)](#26-from-shared-secret-to-symmetric-key-hkdf)
  - [3. ECIES-Style Encryption with AES (P‑256)](#3-ecies-style-encryption-with-aes-p256)
    - [3.0 Server Static EC Key Pair (Two Styles)](#30-server-static-ec-key-pair-two-styles)
      - [Option A – Classical EC](#option-a--classical-ec-2)
      - [Option B – `genpkey -algorithm EC`](#option-b--genpkey--algorithm-ec-2)
  - [3.1 ECIES Encryption (Client → Server, P‑256)](#31-ecies-encryption-client--server-p256)
    - [3.1.1 Generate Ephemeral EC Key (Client, Two Styles)](#311-generate-ephemeral-ec-key-client-two-styles)
    - [3.1.2 Compute Shared Secret with Server Public Key](#312-compute-shared-secret-with-server-public-key)
    - [3.1.3 Derive AES Key via HKDF](#313-derive-aes-key-via-hkdf)
    - [3.1.4 Get AES Key in Hex (for `enc -K`)](#314-get-aes-key-in-hex-for-enc--k)
    - [3.1.5 AES Encryption (CLI-Friendly ECIES “E”)](#315-aes-encryption-cli-friendly-ecies-e)
  - [3.2 ECIES Decryption (Server, P‑256)](#32-ecies-decryption-server-p256)
    - [3.2.1 Compute Shared Secret with Client Ephemeral Public Key](#321-compute-shared-secret-with-client-ephemeral-public-key)
    - [3.2.2 Derive AES Key via HKDF (Same Parameters)](#322-derive-aes-key-via-hkdf-same-parameters)
    - [3.2.3 AES Decryption](#323-aes-decryption)
  - [4. Mathematical Summary (for Lecture Slides)](#4-mathematical-summary-for-lecture-slides)
    - [4.1 ECDHE (P‑256)](#41-ecdhe-p256)
    - [4.2 ECIES (P‑256)](#42-ecies-p256)
  - [5. X25519 with `genpkey -algorithm` (Modern ECDH)](#5-x25519-with-genpkey--algorithm-modern-ecdh)
    - [5.1 Generate X25519 Key Pairs (A and B)](#51-generate-x25519-key-pairs-a-and-b)
    - [5.2 Derive X25519 Shared Secret](#52-derive-x25519-shared-secret)
    - [5.3 HKDF and AES (Same Pattern as P‑256)](#53-hkdf-and-aes-same-pattern-as-p256)
  - [6. Recommended Parameters (for “Best Practice” Slide)](#6-recommended-parameters-for-best-practice-slide)

## 0. Quick Setup & Checks

### 0.1 Select the OpenSSL You Want

Make sure you are using the intended `openssl.exe` (e.g. from Apache or your latest openssl library):

```cmd
where openssl
set "PATH=C:\Apache24\bin;%PATH%"
where openssl
openssl version -a
```

Confirm it shows something like `OpenSSL 3.1.7 ...` and that `C:\Apache24\bin\openssl.exe` is first in `where openssl`.

### 0.2 Create a Working Directory

```cmd
mkdir ecc_demo
cd ecc_demo
```

---

## 1. Curve Parameters & Algorithms

### 1.1 List Classical EC Curves & Modern Algorithms

**List classical EC named curves (Weierstrass / binary / brainpool):**

```cmd
openssl ecparam -list_curves
```

Scroll to find `prime256v1` (sometimes called `P-256`).

**List all public‑key algorithms supported by this build (including X25519):**

```cmd
openssl list -public-key-algorithms
```

You should see entries like **X25519**, **X448**, **ED25519**, **ED448**, **ML-KEM**, etc.

> Note: `ecparam -list_curves` shows only classical EC curves.  
> Curves like **X25519/X448** are exposed as separate algorithms via `genpkey -algorithm`, not via `ecparam`.

### 1.2 Show Parameters of `prime256v1` (No Keys Yet)

```cmd
openssl ecparam -name prime256v1 -param_enc explicit -text -noout
```

You will see parameters:

- prime **p**
- coefficients **a, b**
- base point **G = (Gx, Gy)**
- order **n**
- cofactor **h**

### 1.3 Export & Re‑Load Curve Parameters (Classical EC)

**Export curve parameters to a file:**

```cmd
openssl ecparam -name prime256v1 -param_enc explicit -out curve_params.pem
```

**View exported parameters from the file:**

```cmd
openssl ecparam -in curve_params.pem -text -noout
```

You now have a reusable `curve_params.pem` describing the curve (no keys inside).
Generator (uncompressed): 0x04∥X∥Y
Generator (compressed): prefix∥X
prefix = 0x02 if y is even
prefix = 0x03 if y is odd

### 1.4 Private & Public Keys — Concept + Two OpenSSL Styles

Conceptual ECC on a prime field:

- Curve over $ \mathbb{F}_p $:  
  \( y^2 = x^3 + ax + b \mod p \)
- Generator point **G** with order **n** and cofactor **h**.
- **Private key**: random \( d \in [1, n-1] \)
- **Public key**: \( Q = d \cdot G \).

OpenSSL gives you **two ways** to work with EC keys:

1. **Classical EC interface** (`ecparam` + `ec`)
2. **Generic EVP interface** (modern) with `genpkey` + `pkey`

We show both for `prime256v1`.

#### 1.4.1 Classical EC: `ecparam` + `ec` (P‑256)

**Generate an EC private key (P-256):**

```cmd
openssl ecparam -name prime256v1 -genkey -noout -out ec_priv.pem
```

**Inspect the EC private key and its public point:**

```cmd
openssl ec -in ec_priv.pem -text -noout
```

You will see:

- `priv:` → the scalar \( d \)
- `pub:` → point \( Q = (x, y) \)

**Export the public key only (PEM):**

```cmd
openssl ec -in ec_priv.pem -pubout -out ec_pub.pem
```

Pattern: `*.pem` for private, `*_pub.pem` for public.

#### 1.4.2 Modern EVP: `genpkey -algorithm EC` (P‑256)

**Generate an EC key using the generic EVP interface (still prime256v1):**

```cmd
openssl genpkey -algorithm EC ^
  -pkeyopt ec_paramgen_curve:prime256v1 ^
  -out ec_priv_genpkey.pem
```

**Inspect this key (generic `pkey` tool):**

```cmd
openssl pkey -in ec_priv_genpkey.pem -text -noout
```

**Export the public key:**

```cmd
openssl pkey -in ec_priv_genpkey.pem -pubout -out ec_pub_genpkey.pem
```

Functionally this key is the same type as the one from `ecparam`; only the OpenSSL API path differs.

---

## 2. ECDHE — Ephemeral Diffie–Hellman on ECC (P‑256)

Goal: **Client** and **Server** each generate an ephemeral EC key pair and derive the same shared secret.

We show the commands using the **classical EC style**, with **equivalent `genpkey` alternatives** in parallel.

---

### 2.1 Generate Ephemeral Keys (Client)

#### Option A – Classical EC

```cmd
openssl ecparam -name prime256v1 -genkey -noout -out client_eph.pem
openssl ec -in client_eph.pem -pubout -out client_eph_pub.pem
```

#### Option B – `genpkey -algorithm EC`

```cmd
openssl genpkey -algorithm EC ^
  -pkeyopt ec_paramgen_curve:prime256v1 ^
  -out client_eph.pem
openssl pkey -in client_eph.pem -pubout -out client_eph_pub.pem
```

Files on client side:

- `client_eph.pem` — client ephemeral private key (keep secret)
- `client_eph_pub.pem` — client ephemeral public key (send to server)

---

### 2.2 Generate Ephemeral Keys (Server)

#### Option A – Classical EC

```cmd
openssl ecparam -name prime256v1 -genkey -noout -out server_eph.pem
openssl ec -in server_eph.pem -pubout -out server_eph_pub.pem
```

#### Option B – `genpkey -algorithm EC`

```cmd
openssl genpkey -algorithm EC ^
  -pkeyopt ec_paramgen_curve:prime256v1 ^
  -out server_eph.pem
openssl pkey -in server_eph.pem -pubout -out server_eph_pub.pem
```

Files on server side:

- `server_eph.pem` — server ephemeral private key (keep secret)
- `server_eph_pub.pem` — server ephemeral public key (send to client)

---

### 2.3 Conceptual Flow (Client ↔ Server)

- Client secret scalar: **dC**
- Client public: **QC = dC·G**
- Server secret scalar: **dS**
- Server public: **QS = dS·G**

They exchange **QC**, **QS**.

---

### 2.4 Compute Shared Secret with `pkeyutl`

Both sides perform an ECDH derive.

#### 2.4.1 Client → compute shared secret

(Client has `client_eph.pem`, `server_eph_pub.pem`):

```cmd
openssl pkeyutl -derive ^
  -inkey client_eph.pem ^
  -peerkey server_eph_pub.pem ^
  -out client_shared.bin
```

This computes:
$$
S = d_C \cdot Q_S = d_C \cdot (d_S \cdot G)
$$

#### 2.4.2 Server → compute shared secret

(Server has `server_eph.pem`, `client_eph_pub.pem`):

```cmd
openssl pkeyutl -derive ^
  -inkey server_eph.pem ^
  -peerkey client_eph_pub.pem ^
  -out server_shared.bin
```

This computes:
$$
S = d_S \cdot Q_C = d_S \cdot (d_C \cdot G)
$$

Mathematically both are the same point \( S = (x, y) \).

---

### 2.5 Verify Shared Secret Equality

Copy both `client_shared.bin` and `server_shared.bin` to the same machine for verification.

**Compute hashes and compare:**

```cmd
openssl dgst -sha256 client_shared.bin
openssl dgst -sha256 server_shared.bin
```

The SHA-256 digests must be identical.

(Alternatively, on systems with `xxd`):

```cmd
xxd -p client_shared.bin
xxd -p server_shared.bin
```

The hex output should match exactly.

---

### 2.6 From Shared Secret to Symmetric Key (HKDF)

We usually take the **x-coordinate** or feed the full point to a KDF. With the OpenSSL CLI we treat `*_shared.bin` as the **KDF input**.

**Step 1 — convert shared secret to hex (Windows‑friendly):**

```cmd
xxd -p client_shared.bin > client_shared_hex.txt
```

Open `client_shared_hex.txt`, copy the one-line hex string (no spaces, no newlines).

**Step 2 — derive a 32-byte key (AES-256) via HKDF-SHA256:**

```cmd
openssl kdf -keylen 32 ^
  -kdfopt digest:sha256 ^
  -kdfopt hexkey:PASTE_SHARED_HEX_HERE ^
  -kdfopt salt:classdemo ^
  -kdfopt info:ECDHE ^
  HKDF > ecdhe_key.bin
```

You now have a symmetric 256-bit key in `ecdhe_key.bin`.

Formula view:

$$
K = \text{HKDF}_{\text{SHA-256}}( \text{shared\_secret}, \text{salt}, \text{info}, 32\ \text{bytes} )
$$

---

## 3. ECIES-Style Encryption with AES (P‑256)

Conceptually, **ECIES = ECDH + KDF + symmetric cipher (+ MAC / AEAD)**.

Common pattern:

- Server has **static key pair** \( (d_S, Q_S) \).
- Client creates **ephemeral key** \( (d_E, Q_E) \).
- Shared secret: \( S = d_E \cdot Q_S = d_S \cdot Q_E \).
- Derive **KE** (encryption key) and possibly **KM** (MAC key) with HKDF.

> 🔐 **Real-world recommendation:**  
> Use **AES-GCM** or **ChaCha20-Poly1305** via the EVP API (or high-level libs).  
> `openssl enc` CLI does **not** support AEAD modes like GCM and does **not** handle authentication tags.  
> Below, we use **AES-256-CTR** in `enc` just to demonstrate the “E” (encryption) part of ECIES on the command line.

---

### 3.0 Server Static EC Key Pair (Two Styles)

#### Option A – Classical EC

```cmd
openssl ecparam -name prime256v1 -genkey -noout -out server_static.pem
openssl ec -in server_static.pem -pubout -out server_pub.pem
```

#### Option B – `genpkey -algorithm EC`

```cmd
openssl genpkey -algorithm EC ^
  -pkeyopt ec_paramgen_curve:prime256v1 ^
  -out server_static.pem
openssl pkey -in server_static.pem -pubout -out server_pub.pem
```

Server keeps:

- `server_static.pem` — static private EC key **dS**
- `server_pub.pem` — static public EC key **QS = dS·G** (share with clients)

---

## 3.1 ECIES Encryption (Client → Server, P‑256)

Assume:

- Client has plaintext file: `plaintext.txt`.
- Client has server’s public key: `server_pub.pem`.

Conceptual steps (matching your notation):

1. Client picks a fresh **ephemeral private key** \( d_E \) and computes \( Q_E = d_E \cdot G \).
2. Client computes shared secret \( S = d_E \cdot Q_S \).
3. From \( S_x \) (or whole S) derive:
   - **KE** — AES encryption key  
   - **KM** — optional MAC key  
4. Encrypt plaintext using **KE** (here AES-256-CTR).
5. Output:  
   $$
   \text{ECIES} = Q_E \parallel IV \parallel \text{ciphertext}
   $$
   (plus tag if using AEAD in real life).

### 3.1.1 Generate Ephemeral EC Key (Client, Two Styles)

**Option A – Classical EC**

```cmd
openssl ecparam -name prime256v1 -genkey -noout -out eph_key.pem
openssl ec -in eph_key.pem -pubout -out eph_pub.pem
```

**Option B – `genpkey -algorithm EC`**

```cmd
openssl genpkey -algorithm EC ^
  -pkeyopt ec_paramgen_curve:prime256v1 ^
  -out eph_key.pem
openssl pkey -in eph_key.pem -pubout -out eph_pub.pem
```

- `eph_key.pem` — ephemeral private key (dE)
- `eph_pub.pem` — ephemeral public key (QE) to send with ciphertext

### 3.1.2 Compute Shared Secret with Server Public Key

```cmd
openssl pkeyutl -derive ^
  -inkey eph_key.pem ^
  -peerkey server_pub.pem ^
  -out shared_secret.bin
```

This is ECIES shared secret \( S \).

### 3.1.3 Derive AES Key via HKDF

Use HKDF-SHA256 to derive 32-byte **KE** from the shared secret.

**Convert shared secret to hex:**

```cmd
xxd -p shared_secret.bin > shared_secret_hex.txt
```

Open `shared_secret_hex.txt` and copy the single hex string.

**Derive 32-byte AES key (KE):**

```cmd
openssl kdf -keylen 32 ^
  -kdfopt digest:sha256 ^
  -kdfopt hexkey:PASTE_SHARED_HEX_HERE ^
  -kdfopt salt:00010203 ^
  -kdfopt info:ECIES ^
  HKDF > aes_key.bin
```

If you wanted **KE || KM (64 bytes)**, you’d set `-keylen 64` and then split the result into two 32-byte keys.

### 3.1.4 Get AES Key in Hex (for `enc -K`)

```cmd
xxd -p aes_key.bin > aes_key_hex.txt
```

Open `aes_key_hex.txt`, copy the 64-hex-char key (32 bytes).

### 3.1.5 AES Encryption (CLI-Friendly ECIES “E”)

We use **AES-256-CTR** with a fixed IV (for demo only).  
For real security you must use a **random IV** per message and send it along.

**Encrypt:**

```cmd
openssl enc -aes-256-ctr -nosalt ^
  -in plaintext.txt ^
  -out ciphertext.bin ^
  -K PASTE_AES_KEY_HEX_HERE ^
  -iv 00000000000000000000000000000000
```

Notes:

- `-nosalt` ensures no `Salted__` header; ECIES usually wants clean binary.
- IV here is 128 bits of zeros (demo only). In practice: random IV.

**What you send to the server (conceptually):**

- `eph_pub.pem` (QE)
- `IV` (here the all-zero hex string, or a random IV)
- `ciphertext.bin`

So the ECIES “ciphertext” structure is:

$$
\text{ECIES} = Q_E \parallel IV \parallel \text{ciphertext}
$$

(If using AEAD like AES-GCM in real code, you’d also append **tag**.)

---

## 3.2 ECIES Decryption (Server, P‑256)

Server receives:

- `eph_pub.pem` — client’s ephemeral public key \( Q_E \)
- `ciphertext.bin`
- `IV` (same value used by client)

Server has its static private key `server_static.pem`.

### 3.2.1 Compute Shared Secret with Client Ephemeral Public Key

```cmd
openssl pkeyutl -derive ^
  -inkey server_static.pem ^
  -peerkey eph_pub.pem ^
  -out shared_secret_srv.bin
```

This computes \( S = d_S \cdot Q_E \), which must equal the client’s `shared_secret.bin`.

(You can verify with SHA-256 as before.)

### 3.2.2 Derive AES Key via HKDF (Same Parameters)

```cmd
xxd -p shared_secret_srv.bin > shared_secret_srv_hex.txt
```

Copy the hex string and run:

```cmd
openssl kdf -keylen 32 ^
  -kdfopt digest:sha256 ^
  -kdfopt hexkey:PASTE_SHARED_SRV_HEX_HERE ^
  -kdfopt salt:00010203 ^
  -kdfopt info:ECIES ^
  HKDF > aes_key_srv.bin
```

Now `aes_key_srv.bin` should be identical to the client’s `aes_key.bin`.  
(Confirm: `openssl dgst -sha256 aes_key.bin aes_key_srv.bin`.)

Convert to hex:

```cmd
xxd -p aes_key_srv.bin > aes_key_srv_hex.txt
```

### 3.2.3 AES Decryption

Using the same IV and key:

```cmd
openssl enc -d -aes-256-ctr -nosalt ^
  -in ciphertext.bin ^
  -out decrypted.txt ^
  -K PASTE_AES_KEY_HEX_HERE ^
  -iv 00000000000000000000000000000000
```

Now `decrypted.txt` should match `plaintext.txt`.

- On Windows:

```cmd
fc /b plaintext.txt decrypted.txt
```

- On Linux/macOS:

```bash
diff plaintext.txt decrypted.txt
```

---

## 4. Mathematical Summary (for Lecture Slides)

### 4.1 ECDHE (P‑256)

Client:

1. \( d_C \xleftarrow{\$} [1, n-1] \)  
   \( Q_C = d_C \cdot G \)
2. Send \( Q_C \) to server.

Server:

1. \( d_S \xleftarrow{\$} [1, n-1] \)  
   \( Q_S = d_S \cdot G \)
2. Send \( Q_S \) to client.

Shared secret:

- Client computes: \( S = d_C \cdot Q_S \)
- Server computes: \( S = d_S \cdot Q_C \)

Key derivation:

$$
K = \text{HKDF}(x(S), \text{salt}, \text{info}, \text{output\_length})
$$

(We use full `shared_shared.bin` in HKDF on CLI; conceptually you can also use only the x-coordinate.)

---

### 4.2 ECIES (P‑256)

**Encryption (Client):**

1. Generate ephemeral \( d_E \), \( Q_E = d_E \cdot G \).
2. Compute shared secret:
   $$
   S = d_E \cdot Q_S
   $$
3. Derive keys (for theory):
   $$
   K_E \parallel K_M = \text{HKDF}(x(S), \text{salt}, \text{info}, 64\ \text{bytes})
   $$
4. Encrypt (ideally AEAD):
   $$
   (\text{ciphertext}, \text{tag}) = \text{AEAD-ENC}_{K_E}(\text{plaintext}, \text{aad})
   $$
5. Send:
   $$
   \text{ECIES} = Q_E \parallel IV \parallel \text{ciphertext} \parallel \text{tag}
   $$

**Decryption (Server):**

1. Compute:
   $$
   S = d_S \cdot Q_E
   $$
2. Derive same \( K_E, K_M \).
3. Decrypt and verify:
   $$
   \text{plaintext} = \text{AEAD-DEC}_{K_E}(\text{ciphertext}, \text{tag}, \text{aad})
   $$

On the **CLI demo** we replaced AEAD with **AES-256-CTR** and omitted the tag, but the math and ECDH/HKDF parts remain identical.

---

## 5. X25519 with `genpkey -algorithm` (Modern ECDH)

`X25519` does **not** appear in `ecparam -list_curves`, but it appears in `openssl list -public-key-algorithms` and is used via `genpkey -algorithm X25519`.

### 5.1 Generate X25519 Key Pairs (A and B)

Party A ("client"):

```cmd
openssl genpkey -algorithm X25519 -out A_x25519_priv.pem
openssl pkey -in A_x25519_priv.pem -pubout -out A_x25519_pub.pem
```

Party B ("server"):

```cmd
openssl genpkey -algorithm X25519 -out B_x25519_priv.pem
openssl pkey -in B_x25519_priv.pem -pubout -out B_x25519_pub.pem
```

### 5.2 Derive X25519 Shared Secret

On A:

```cmd
openssl pkeyutl -derive ^
  -inkey A_x25519_priv.pem ^
  -peerkey B_x25519_pub.pem ^
  -out A_x25519_shared.bin
```

On B:

```cmd
openssl pkeyutl -derive ^
  -inkey B_x25519_priv.pem ^
  -peerkey A_x25519_pub.pem ^
  -out B_x25519_shared.bin
```

Verify equality:

```cmd
openssl dgst -sha256 A_x25519_shared.bin
openssl dgst -sha256 B_x25519_shared.bin
```

The digests must match.

### 5.3 HKDF and AES (Same Pattern as P‑256)

On one side (A):

```cmd
xxd -p A_x25519_shared.bin > A_x25519_shared_hex.txt
```

Then derive a 32-byte AES key:

```cmd
openssl kdf -keylen 32 ^
  -kdfopt digest:sha256 ^
  -kdfopt hexkey:PASTE_SHARED_HEX_HERE ^
  -kdfopt salt:X25519demo ^
  -kdfopt info:X25519-KDF ^
  HKDF > x25519_aes_key.bin
```

Convert key to hex:

```cmd
xxd -p x25519_aes_key.bin > x25519_aes_key_hex.txt
```

Encrypt (demo only, AES-256-CTR):

```cmd
openssl enc -aes-256-ctr -nosalt ^
  -in plaintext.txt ^
  -out x25519_cipher.bin ^
  -K PASTE_AES_KEY_HEX_HERE ^
  -iv 00000000000000000000000000000000
```

The other side repeats HKDF on its `B_x25519_shared.bin`, gets the same AES key and decrypts with the same IV.

---

## 6. Recommended Parameters (for “Best Practice” Slide)

- **Curves / Key Exchange**
  - P-256 (`prime256v1`), P-384 (classical EC)
  - **X25519** for modern ECDH (widely used in TLS)
- **Signatures**
  - ECDSA over P-256/P-384, or **Ed25519/Ed448** where available
- **Symmetric Cipher**
  - **AES-256-GCM** (or ChaCha20-Poly1305) in real implementations
  - AES-256-CTR/CBC only for demos or legacy compatibility
- **KDF**
  - HKDF-SHA256 (or HKDF-SHA384)
- **Key types / patterns**
  - ECDHE (P-256/X25519) for ephemeral key exchange (forward secrecy)
  - ECIES-style (ephemeral→static) for encrypting to a long-term public key
