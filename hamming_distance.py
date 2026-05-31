"""
Assignment 2: Hamming Distance

Hamming Distance（漢明距離）是指兩個相同長度字符串的對應位置不同字符的個數
例如: "1011101" 和 "1001001" 的 Hamming Distance 是 2

這個模組提供多種方法來計算 Hamming Distance
"""

import time
import random
import string


class HammingDistance:
    """Hamming Distance 計算的類實現"""
    
    @staticmethod
    def hamming_distance(s1: str, s2: str) -> int:
        """
        方法1: 基本迭代方法
        逐位比較兩個字符串，計算不同位置的個數
        
        時間複雜度: O(n)，其中 n 是字符串的長度
        空間複雜度: O(1)
        
        Args:
            s1: 第一個字符串
            s2: 第二個字符串
            
        Returns:
            Hamming Distance（不同位置的個數）
            
        Raises:
            ValueError: 如果兩個字符串長度不同或為 None
        """
        # 驗證輸入
        if s1 is None or s2 is None:
            raise ValueError("輸入字符串不能為 None")
        
        if len(s1) != len(s2):
            raise ValueError("兩個字符串必須長度相同")
        
        distance = 0
        
        # 逐位比較，時間複雜度 O(n)
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                distance += 1
        
        return distance
    
    @staticmethod
    def hamming_distance_binary(binary1: str, binary2: str) -> int:
        """
        方法2: 使用位運算方法（適用於二進制字符串）
        使用 XOR 運算查找不同的位
        
        時間複雜度: O(n)，其中 n 是二進制字符串的長度
        空間複雜度: O(1)
        
        Args:
            binary1: 第一個二進制字符串
            binary2: 第二個二進制字符串
            
        Returns:
            Hamming Distance
            
        Raises:
            ValueError: 如果輸入不是二進制字符串或長度不同
        """
        if binary1 is None or binary2 is None:
            raise ValueError("輸入字符串不能為 None")
        
        if len(binary1) != len(binary2):
            raise ValueError("兩個字符串必須長度相同")
        
        distance = 0
        
        # 使用 XOR 運算進行位比較
        for i in range(len(binary1)):
            try:
                bit1 = int(binary1[i])
                bit2 = int(binary2[i])
            except ValueError:
                raise ValueError("輸入必須是二進制字符串（僅包含 0 和 1）")
            
            # 如果位不同，XOR 結果為 1
            distance += bit1 ^ bit2
        
        return distance
    
    @staticmethod
    def hamming_distance_list_comprehension(s1: str, s2: str) -> int:
        """
        方法3: 使用列表推導式方法
        更 Pythonic 的實現方式
        
        時間複雜度: O(n)，其中 n 是字符串的長度
        空間複雜度: O(n)（創建列表）
        
        Args:
            s1: 第一個字符串
            s2: 第二個字符串
            
        Returns:
            Hamming Distance
        """
        if s1 is None or s2 is None:
            raise ValueError("輸入字符串不能為 None")
        
        if len(s1) != len(s2):
            raise ValueError("兩個字符串必須長度相同")
        
        # 使用列表推導式和 sum() 函數
        return sum(c1 != c2 for c1, c2 in zip(s1, s2))
    
    @staticmethod
    def hamming_distance_integer(x: int, y: int) -> int:
        """
        方法4: 計算兩個整數的 Hamming Distance
        使用位運算計算兩個整數的 Hamming Distance
        
        時間複雜度: O(log n)，其中 n 是較大整數的大小
        空間複雜度: O(1)
        
        Args:
            x: 第一個整數
            y: 第二個整數
            
        Returns:
            Hamming Distance（不同的位個數）
        """
        # XOR 運算得到不同位為 1 的數
        xor = x ^ y
        distance = 0
        
        # 計算 xor 中有多少個 1
        while xor > 0:
            # 檢查最後一位是否為 1
            distance += xor & 1
            # 右移一位
            xor >>= 1
        
        return distance
    
    @staticmethod
    def hamming_distance_integer_optimized(x: int, y: int) -> int:
        """
        方法5: 整數 Hamming Distance 的優化版本
        使用 Brian Kernighan's Algorithm
        只計算 1 的個數，跳過 0 的位
        
        時間複雜度: O(k)，其中 k 是 XOR 結果中 1 的個數
        空間複雜度: O(1)
        
        Args:
            x: 第一個整數
            y: 第二個整數
            
        Returns:
            Hamming Distance
        """
        # XOR 運算得到不同位為 1 的數
        xor = x ^ y
        distance = 0
        
        # 每次迭代移除一個 1，直到 xor 為 0
        while xor > 0:
            # n & (n-1) 移除最後一個 1
            xor &= (xor - 1)
            distance += 1
        
        return distance
    
    @staticmethod
    def hamming_distance_builtin(x: int, y: int) -> int:
        """
        方法6: 使用 Python 內建函數
        使用 bin() 和 count() 方法
        
        時間複雜度: O(log n)，其中 n 是較大整數的大小
        空間複雜度: O(log n)（字符串表示）
        
        Args:
            x: 第一個整數
            y: 第二個整數
            
        Returns:
            Hamming Distance
        """
        # XOR 後轉換為二進制字符串，計算 '1' 的個數
        return bin(x ^ y).count('1')


def test_string_hamming_distance():
    """測試字符串 Hamming Distance"""
    print("字符串方法:")
    test_cases = [
        ("karolin", "kathrin", 3),
        ("hello", "hallo", 1),
        ("abc", "abc", 0),
        ("1011101", "1001001", 2),
    ]
    for s1, s2, expected in test_cases:
        result = HammingDistance.hamming_distance(s1, s2)
        status = "✓" if result == expected else "✗"
        print(f"  ({s1}, {s2}): {result} {status}")


def test_binary_hamming_distance():
    """測試二進制字符串 Hamming Distance"""
    print("二進制方法:")
    test_cases = [
        ("1011101", "1001001", 2),
        ("1010", "1010", 0),
        ("0000", "1111", 4),
    ]
    for binary1, binary2, expected in test_cases:
        result = HammingDistance.hamming_distance_binary(binary1, binary2)
        status = "✓" if result == expected else "✗"
        print(f"  ({binary1}, {binary2}): {result} {status}")


def test_integer_hamming_distance():
    """測試整數 Hamming Distance"""
    print("整數位運算方法:")
    test_cases = [
        (1, 4, 2),
        (3, 1, 1),
        (0, 0, 0),
        (7, 4, 2),
    ]
    for x, y, expected in test_cases:
        result = HammingDistance.hamming_distance_integer(x, y)
        status = "✓" if result == expected else "✗"
        print(f"  ({x}, {y}): {result} {status}")


def test_list_comprehension():
    """測試列表推導式方法"""
    print("列表推導式方法:")
    s1, s2 = "hello", "hallo"
    result = HammingDistance.hamming_distance_list_comprehension(s1, s2)
    print(f"  ({s1}, {s2}): {result} {'✓' if result == 1 else '✗'}")


def test_builtin_method():
    """測試 Python 內建方法"""
    print("內建方法:")
    test_cases = [
        (1, 4, 2),
        (3, 1, 1),
        (0, 0, 0),
    ]
    for x, y, expected in test_cases:
        result = HammingDistance.hamming_distance_builtin(x, y)
        status = "✓" if result == expected else "✗"
        print(f"  ({x}, {y}): {result} {status}")


def generate_random_string(length: int) -> str:
    """生成隨機字符串"""
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def performance_test():
    """性能測試，比較不同方法的執行時間"""
    print("\n性能測試 (字符串 10K 迭代 + 整數 1M 迭代):")
    
    s1 = generate_random_string(1000)
    s2 = generate_random_string(1000)
    
    start_time = time.perf_counter()
    for _ in range(10000):
        HammingDistance.hamming_distance(s1, s2)
    method1_time = (time.perf_counter() - start_time) * 1000
    
    start_time = time.perf_counter()
    for _ in range(10000):
        HammingDistance.hamming_distance_list_comprehension(s1, s2)
    method3_time = (time.perf_counter() - start_time) * 1000
    
    print(f"  基本迭代: {method1_time:.2f} ms")
    print(f"  推導式: {method3_time:.2f} ms")
    
    x, y = 12345678, 87654321
    
    start_time = time.perf_counter()
    for _ in range(1000000):
        HammingDistance.hamming_distance_integer(x, y)
    method4_time = (time.perf_counter() - start_time) * 1000
    
    start_time = time.perf_counter()
    for _ in range(1000000):
        HammingDistance.hamming_distance_integer_optimized(x, y)
    method5_time = (time.perf_counter() - start_time) * 1000
    
    start_time = time.perf_counter()
    for _ in range(1000000):
        HammingDistance.hamming_distance_builtin(x, y)
    method6_time = (time.perf_counter() - start_time) * 1000
    
    print(f"  位運算: {method4_time:.2f} ms")
    print(f"  優化版本: {method5_time:.2f} ms")
    print(f"  內建方法: {method6_time:.2f} ms")


def main():
    """主程序"""
    print("=== Hamming Distance 測試結果 ===\n")
    
    test_string_hamming_distance()
    test_binary_hamming_distance()
    test_list_comprehension()
    test_integer_hamming_distance()
    test_builtin_method()
    performance_test()
    
    print("\n=== 完成 ===")


if __name__ == "__main__":
    main()