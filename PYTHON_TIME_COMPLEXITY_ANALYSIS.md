# Assignment 2: Hamming Distance - Python 版本時間複雜度分析

## 定義
**Hamming Distance（漢明距離）** 是指兩個相同長度的字符串或整數中，對應位置上不同元素的個數。

---

## 方法1：基本迭代方法 (Basic Iteration)

### 實現
```python
@staticmethod
def hamming_distance(s1: str, s2: str) -> int:
    if len(s1) != len(s2):
        raise ValueError("兩個字符串必須長度相同")
    
    distance = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1
    
    return distance
```

### 時間複雜度分析
- **時間複雜度：O(n)**
  - 其中 n 是字符串的長度
  - 需要遍歷每個字符一次進行比較
  - 每次字符存取操作 `s1[i]` 在 Python 中是 O(1) 時間
  - 總共執行 n 次循環
  - 因此總時間為 n × O(1) = O(n)

- **空間複雜度：O(1)**
  - 僅使用常數額外空間（distance 變數和循環計數器 i）
  - 不依賴於輸入大小

### 最佳/平均/最壞情況
- **最佳情況：O(n)** - 即使完全相同，仍需遍歷所有字符
- **平均情況：O(n)** - 平均需要遍歷所有字符
- **最壞情況：O(n)** - 所有字符都不同，仍需遍歷所有字符

---

## 方法2：二進制位運算方法 (Binary Bit Operation)

### 實現
```python
@staticmethod
def hamming_distance_binary(binary1: str, binary2: str) -> int:
    distance = 0
    for i in range(len(binary1)):
        bit1 = int(binary1[i])
        bit2 = int(binary2[i])
        distance += bit1 ^ bit2  # XOR 運算
    
    return distance
```

### 時間複雜度分析
- **時間複雜度：O(n)**
  - n 是二進制字符串的長度
  - 循環執行 n 次
  - 每次迭代包括：
    - `int(binary1[i])` 轉換：O(1)
    - XOR 運算：O(1)
  - 總計：n × O(1) = O(n)

- **空間複雜度：O(1)**
  - 僅使用常數額外空間

### 特點
- 使用 XOR（異或）運算的特性：1^1=0, 0^0=0, 1^0=1, 0^1=1
- XOR 運算在二進制操作中效率很高

---

## 方法3：列表推導式方法 (List Comprehension)

### 實現
```python
@staticmethod
def hamming_distance_list_comprehension(s1: str, s2: str) -> int:
    return sum(c1 != c2 for c1, c2 in zip(s1, s2))
```

### 時間複雜度分析
- **時間複雜度：O(n)**
  - `zip(s1, s2)` 創建迭代器對：O(n)
  - 推導式遍歷：O(n)
  - `sum()` 操作：O(n)
  - 總計：O(n)

- **空間複雜度：O(1)**
  - `zip()` 創建迭代器（不複製元素）
  - 生成器表達式只在內存中保持一個元素
  - 空間為常數級別

### 優勢
- 最 Pythonic 的寫法
- 代碼簡潔清晰
- 使用生成器而非列表，性能優異
- 比傳統循環更快

---

## 方法4：整數位運算方法 (Integer Bitwise Operation)

### 實現
```python
@staticmethod
def hamming_distance_integer(x: int, y: int) -> int:
    xor = x ^ y
    distance = 0
    
    while xor > 0:
        distance += xor & 1  # 檢查最後一位
        xor >>= 1            # 右移
    
    return distance
```

### 時間複雜度分析
- **時間複雜度：O(log n)**
  - 其中 n 是較大整數的值
  - 對於 32 位整數，最多循環 32 次
  - 對於 64 位整數，最多循環 64 次
  - 一般表示為 O(log₂ n) 或 O(32)

- **空間複雜度：O(1)**
  - 僅使用常數額外空間

### 步驟分析
1. XOR 運算：O(1) - 得到不同位的數字
2. 循環執行：O(log n) - 整數的位數
3. 每次迭代：O(1) - 與和右移操作

---

## 方法5：整數優化方法 - Brian Kernighan's Algorithm

### 實現
```python
@staticmethod
def hamming_distance_integer_optimized(x: int, y: int) -> int:
    xor = x ^ y
    distance = 0
    
    while xor > 0:
        xor &= (xor - 1)  # 移除最後一個 1
        distance += 1
    
    return distance
```

### 時間複雜度分析
- **時間複雜度：O(k)**
  - k 是 XOR 結果中 1 的個數
  - 僅統計 1 的個數，不遍歷 0 的位
  - 最壞情況仍為 O(log n)，但平均情況更優

- **空間複雜度：O(1)**
  - 僅使用常數額外空間

### 優化原理
- 運算 `n & (n-1)` 能移除 n 的最後一個 1 位
- 不需要逐位檢查，直接計算 1 的個數
- 當 1 的個數較少時效率顯著提高

### 例子
```
n = 13 (二進制: 1101)
第1次: 1101 & 1100 = 1100 (移除最後一個1)
第2次: 1100 & 1011 = 1000
第3次: 1000 & 0111 = 0000
結果: 3 個 1
```

---

## 方法6：Python 內建方法 (Built-in Method)

### 實現
```python
@staticmethod
def hamming_distance_builtin(x: int, y: int) -> int:
    return bin(x ^ y).count('1')
```

### 時間複雜度分析
- **時間複雜度：O(log n)**
  - `bin()` 轉換為二進制字符串：O(log n)
  - `count('1')` 計數：O(log n)
  - 總計：O(log n)

- **空間複雜度：O(log n)**
  - 需要存儲二進制字符串
  - 字符串長度為整數的位數

### 特點
- 充分利用 Python 內建函數
- 代碼最簡潔
- 性能最優（C 語言實現）
- 最推薦的方法

---

## 複雜度比較表

| 方法 | 時間複雜度 | 空間複雜度 | 適用場景 | 優勢 |
|------|----------|----------|--------|------|
| 基本迭代 | O(n) | O(1) | 通用字符串 | 簡單易懂 |
| 二進制位運算 | O(n) | O(1) | 二進制字符串 | 明確意圖 |
| 列表推導式 | O(n) | O(1) | 字符串 | Pythonic，高效 |
| 整數位運算 | O(log n) | O(1) | 整數輸入 | 理解位操作 |
| 優化整數 | O(k) | O(1) | 整數輸入 | 最優平均性能 |
| Python 內建 | O(log n) | O(log n) | 整數輸入 | **最快，最簡潔** |

---

## 實際性能結果

根據測試運行結果（1000000 次迭代）：

```
整數方法性能對比：
- 基本位運算：1154.18 ms
- 優化版本：795.20 ms（提升 31%）
- 內建方法：134.79 ms（相對最快！）

字符串方法性能對比：
- 基本迭代：367.64 ms
- 列表推導式：348.14 ms（快 5%）
```

**關鍵發現**：
- Python 內建的 `bin().count()` 性能最優（C 語言實現）
- 列表推導式比傳統循環快
- Brian Kernighan 算法對 1 多的數字性能優勢明顯

---

## 實際應用場景

1. **編碼糾錯**（Hamming Code）
   - 檢測和糾正錯誤
   - 時間複雜度要求：O(n)

2. **DNA 序列比較**
   - 兩條 DNA 鏈的相似度
   - 時間複雜度要求：O(n)

3. **圖像處理**
   - 計算兩個圖像的相似度（將像素值視為二進制）
   - 時間複雜度要求：O(n × m)

4. **推薦系統**
   - 計算用戶特徵向量的距離
   - 時間複雜度要求：O(n)

5. **網絡通信**
   - 數據傳輸中的錯誤檢測
   - 性能要求：O(log n)

---

## Python 特有優勢

### 1. 無位寬限制
```python
# Python 整數可以任意大
x = 2**1000  # 超大整數
y = 2**1000 - 1
HammingDistance.hamming_distance_builtin(x, y)  # 仍然有效
```

### 2. 生成器表達式高效
```python
# 不創建中間列表，節省內存
sum(c1 != c2 for c1, c2 in zip(s1, s2))
```

### 3. 內建函數性能優異
```python
# bin() 和 count() 由 C 實現，極快
bin(x ^ y).count('1')
```

---

## 總結

- **推薦選擇**：
  - 整數輸入：`hamming_distance_builtin()`（最快）
  - 字符串輸入：`hamming_distance_list_comprehension()`（Pythonic 且快）
  - 教學用途：`hamming_distance()`（清晰易懂）

- **記憶要點**：
  - 字符串比較必須 O(n)
  - 整數位運算可以達到 O(log n)
  - XOR 運算是處理二進制差異的關鍵
  - 使用 Python 內建函數獲得最優性能

