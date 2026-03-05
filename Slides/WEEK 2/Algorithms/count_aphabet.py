from collections import Counter
import string

def count_letters_sorted(text):
    # Đưa về chữ thường
    text = text.lower()
    # Lọc chỉ giữ a-z
    filtered = [ch for ch in text if ch in string.ascii_lowercase]
    # Đếm
    counts = Counter(filtered)
    # Sắp xếp theo tần suất giảm dần (nếu bằng nhau thì theo alphabet)
    sorted_counts = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    # In kết quả
    for ch, cnt in sorted_counts:
        print(f"{ch}: {cnt}")


if __name__ == "__main__":
    text = input("Cipher text: ")
    count_letters_sorted(text)
