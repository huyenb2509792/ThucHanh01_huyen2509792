# gen_big_file.py
with open("big_test_file.py", "w", encoding="utf-8") as f:
    for i in range(60000):
        f.write(f"print('Dòng số {i} - Đây là một dòng test để tạo file Python lớn')\n")