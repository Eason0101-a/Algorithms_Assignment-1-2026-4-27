# Assignment 2: Hamming Distance - Python 版本使用說明

## 快速開始

### 執行程式
```bash
python hamming_distance.py
```

---

## 程式說明

本實現包含 **6 種不同的方法** 來計算 Hamming Distance：

### 1. 基本迭代方法 
```python
result = HammingDistance.hamming_distance("hello", "hallo")
# 結果: 1
```
- **適用**：通用字符串比較
- **時間複雜度**：O(n)
- **空間複雜度**：O(1)
- **特點**：簡單直觀，易於理解

### 2. 二進制位運算方法
```python
result = HammingDistance.hamming_distance_binary("1011101", "1001001")
# 結果: 2
```
- **適用**：二進制字符串
- **時間複雜度**：O(n)
- **空間複雜度**：O(1)
- **特點**：使用 XOR 運算，明確意圖

### 3. 列表推導式方法（推薦！）
```python
result = HammingDistance.hamming_distance_list_comprehension("hello", "hallo")
# 結果: 1
```
- **適用**：字符串比較
- **時間複雜度**：O(n)
- **空間複雜度**：O(1)
- **特點**：最 Pythonic，高效簡潔
- **性能**：比傳統循環快約 5%

### 4. 整數位運算方法
```python
result = HammingDistance.hamming_distance_integer(1, 4)
# 結果: 2 (1 = 001, 4 = 100)
```
- **適用**：整數輸入
- **時間複雜度**：O(log n)
- **空間複雜度**：O(1)
- **特點**：逐位檢查，適合理解位操作

### 5. 整數優化方法（Brian Kernighan's Algorithm）
```python
result = HammingDistance.hamming_distance_integer_optimized(3, 1)
# 結果: 1 (3 = 011, 1 = 001)
```
- **適用**：整數輸入，1 的個數較少時
- **時間複雜度**：O(k)，k 為不同位的個數
- **空間複雜度**：O(1)
- **特點**：性能比基本方法快 31%

### 6. Python 內建方法（最快！）
```python
result = HammingDistance.hamming_distance_builtin(1, 4)
# 結果: 2
```
- **適用**：整數輸入
- **時間複雜度**：O(log n)
- **空間複雜度**：O(log n)
- **特點**：**性能最優**（C 語言實現）
- **性能**：比位運算快 10 倍！

---

## 測試用例

程式內含自動測試，執行時將輸出：

### 字符串測試
```
測試: "karolin" 與 "kathrin"
結果: 3, 期望: 3 ✓

測試: "hello" 與 "hallo"
結果: 1, 期望: 1 ✓

測試: "abc" 與 "abc"
結果: 0, 期望: 0 ✓
```

### 二進制測試
```
測試: "1011101" 與 "1001001"
結果: 2, 期望: 2 ✓
```

### 整數測試
```
測試: 1 與 4 (二進制: 0b1 與 0b100)
結果: 2, 期望: 2 ✓

測試: 3 與 1 (二進制: 0b11 與 0b1)
結果: 1, 期望: 1 ✓

測試: 0 與 0
結果: 0, 期望: 0 ✓

測試: 7 與 4 (二進制: 0b111 與 0b100)
結果: 2, 期望: 2 ✓
```

### Python 內建方法測試
```
測試: 1 與 4
結果: 2, 期望: 2 ✓

測試: 3 與 1
結果: 1, 期望: 1 ✓

測試: 0 與 0
結果: 0, 期望: 0 ✓
```

---

## 時間複雜度分析

| 方法 | 時間複雜度 | 空間複雜度 | 說明 |
|------|----------|----------|------|
| 基本迭代 | **O(n)** | O(1) | 遍歷每個字符 |
| 二進制位運算 | **O(n)** | O(1) | 遍歷每個位 |
| 列表推導式 | **O(n)** | O(1) | 高效 Pythonic |
| 整數位運算 | **O(log n)** | O(1) | 遍歷每個二進制位 |
| 優化整數 | **O(k)** | O(1) | 僅計算 1 的個數 |
| Python 內建 | **O(log n)** | O(log n) | **最快** |

> **關鍵概念**：字符串必須遍歷全部字符（O(n)），但整數位運算可在對數時間內完成

---

## 性能測試結果

基於 1000000 次迭代：

```
整數方法性能對比：
基本位運算方法耗時: 1154.18 ms
優化版本方法耗時: 795.20 ms（快 31%）
內建方法耗時: 134.79 ms（快 89%）

字符串方法性能對比：
基本迭代方法耗時: 367.64 ms
列表推導式方法耗時: 348.14 ms（快 5%）
```

**性能排名**：
1. 🏆 Python 內建方法（`bin().count()`）- **最快**
2. 📊 列表推導式（`sum(... for ...)`） - 字符串最快
3. 🔧 優化整數方法（Brian Kernighan）- 平均優秀
4. ⚡ 基本位運算方法 - 穩定可靠
5. 📝 基本迭代方法 - 最易理解

---

## 異常處理

程式包含完整的輸入驗證：

### null/None 檢查
```python
try:
    HammingDistance.hamming_distance(None, "test")
except ValueError as e:
    print(f"錯誤: {e}")
    # 輸出: 輸入字符串不能為 None
```

### 長度檢查
```python
try:
    HammingDistance.hamming_distance("abc", "abcd")
except ValueError as e:
    print(f"錯誤: {e}")
    # 輸出: 兩個字符串必須長度相同
```

### 二進制驗證
```python
try:
    HammingDistance.hamming_distance_binary("1011", "102a")
except ValueError as e:
    print(f"錯誤: {e}")
    # 輸出: 輸入必須是二進制字符串（僅包含 0 和 1）
```

---

## 應用範例

### 編碼理論 - Hamming Code
```python
# 檢測和糾正單位元錯誤的編碼方案
x = 0b1011101
y = 0b1001001
distance = HammingDistance.hamming_distance_integer(x, y)
# 可檢測出 2 個位元翻轉
```

### DNA 序列比對
```python
# 比較兩條 DNA 序列的相似度
dna1 = "ATGC"
dna2 = "GTAC"
distance = HammingDistance.hamming_distance(dna1, dna2)
# 漢明距離衡量遺傳距離
```

### 圖像相似度
```python
# 將圖像像素轉換為二進制向量
img1_hash = "10110101"  # 圖像 1 的 hash
img2_hash = "10101001"  # 圖像 2 的 hash
distance = HammingDistance.hamming_distance_binary(img1_hash, img2_hash)
# 距離越小，圖像越相似
```

### 機器學習 - 推薦系統
```python
# 計算用戶特徵向量的距離
user1_features = 0b1100110011
user2_features = 0b1100101011
distance = HammingDistance.hamming_distance_integer(user1_features, user2_features)
# 距離用於計算相似度
```

---

## 代碼結構

```
hamming_distance.py
├── class HammingDistance:
│   ├── @staticmethod hamming_distance()              [字符串，O(n)]
│   ├── @staticmethod hamming_distance_binary()       [二進制，O(n)]
│   ├── @staticmethod hamming_distance_list_comprehension() [推薦，O(n)]
│   ├── @staticmethod hamming_distance_integer()      [整數，O(log n)]
│   ├── @staticmethod hamming_distance_integer_optimized()  [優化，O(k)]
│   └── @staticmethod hamming_distance_builtin()      [最快，O(log n)]
├── 測試函數:
│   ├── test_string_hamming_distance()
│   ├── test_binary_hamming_distance()
│   ├── test_list_comprehension()
│   ├── test_integer_hamming_distance()
│   ├── test_builtin_method()
│   └── performance_test()
├── 工具函數:
│   ├── generate_random_string()
│   └── main()
```

---

## 關鍵知識點

### 1. XOR（異或）運算的特性
```python
1 ^ 1  # = 0
0 ^ 0  # = 0
1 ^ 0  # = 1
0 ^ 1  # = 1
```
- **應用**：快速找出兩個數不同的位

### 2. 位移運算
```python
x >> 1   # 右移：移除最低位
x >>= 1  # 原地右移
x & 1    # 檢查最低位
```
- **應用**：遍歷整數的每一位

### 3. Brian Kernighan's Algorithm
```python
n & (n - 1)  # 移除最後一個 1
# 例: 13 (1101) & 12 (1100) = 12 (1100)
```
- **效率**：僅計算 1 的個數，跳過 0

### 4. Python 內建函數
```python
bin(13)        # '0b1101' - 二進制字符串
bin(13).count('1')  # 3 - 計算 1 的個數
```
- **優勢**：由 C 實現，極其高效

---

## 執行環境

- **Python 版本**：Python 3.6 或更高版本
- **依賴**：無（使用 Python 標準庫）

### 執行命令
```bash
# 直接執行
python hamming_distance.py

# 或使用 Python 3
python3 hamming_distance.py

# 或在 Windows PowerShell
py hamming_distance.py
```

---

## 編程建議

### 最佳實踐
1. **優先使用內建方法**
   ```python
   # ✓ 推薦
   result = HammingDistance.hamming_distance_builtin(x, y)
   ```

2. **字符串用列表推導式**
   ```python
   # ✓ 推薦
   result = HammingDistance.hamming_distance_list_comprehension(s1, s2)
   ```

3. **避免低效方式**
   ```python
   # ✗ 不推薦（循環字符串）
   for i in range(len(s1)):
       if s1[i] != s2[i]:
           distance += 1
   ```

### 性能優化
- 整數計算優先使用 `bin().count()` 方法
- 字符串推薦列表推導式而非傳統循環
- 對於大規模數據，預先驗證輸入格式

---

## 注意事項

1. **Python 整數無位寬限制**
   - 不同於 Java（32/64 位限制）
   - 可以處理任意大的整數

2. **字符串的不可變性**
   - 字符串是不可變的，所以直接索引很快
   - 不需要考慮編輯成本

3. **性能差異**
   - 實際性能取決於 Python 解釋器版本
   - PyPy 可能有顯著性能差異

