import subprocess

# Ciphertext
cipher_text = "UGH HBG DEHGAH RGCA NTYK HBG BETTQ FYHHGT BLY YTIUIRED AGTIGA"

# Các giá trị a hợp lệ (coprime với 26)
valid_a = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
valid_b = list(range(26))

script_path = "week01_mono.py"

for a in valid_a:
    for b in valid_b:
        try:
            # Gọi lệnh python.exe
            result = subprocess.run(
                ["python.exe", script_path, "affine", "--decrypt",
                 "--a", str(a), "--b", str(b), cipher_text],
                capture_output=True, text=True
            )
            # In ra kết quả (stdout)
            print(f"a={a}, b={b} => {result.stdout.strip()}")
        except Exception as e:
            print(f"[ERROR] a={a}, b={b} => {e}")
