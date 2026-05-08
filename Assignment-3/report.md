# Unit 3 Assignment: Sorting Algorithms Performance Report

## 1. Observed Performance Results
Below are the execution times (in seconds) measured for each algorithm across different dataset sizes and orderings, as captured from the terminal output.

| Algorithm | Size | Order | Time (Seconds) |
| :--- | :--- | :--- | :--- |
| **Insertion Sort** | 1000 | random | 0.01443 |
| **Merge Sort** | 1000 | random | 0.00115 |
| **Quick Sort** | 1000 | random | 0.00085 |
| **Insertion Sort** | 1000 | sorted | 0.00005 |
| **Merge Sort** | 1000 | sorted | 0.00104 |
| **Quick Sort** | 1000 | sorted | 0.00052 |
| **Insertion Sort** | 1000 | reverse | 0.01922 |
| **Merge Sort** | 1000 | reverse | 0.00059 |
| **Quick Sort** | 1000 | reverse | 0.00042 |
| **Insertion Sort** | 5000 | random | 0.31241 |
| **Merge Sort** | 5000 | random | 0.00447 |
| **Quick Sort** | 5000 | random | 0.00344 |
| **Insertion Sort** | 5000 | sorted | 0.00019 |
| **Merge Sort** | 5000 | sorted | 0.00282 |
| **Quick Sort** | 5000 | sorted | 0.00349 |
| **Insertion Sort** | 5000 | reverse | 0.43238 |
| **Merge Sort** | 5000 | reverse | 0.00277 |
| **Quick Sort** | 5000 | reverse | 0.00217 |
| **Insertion Sort** | 10000 | random | 0.84589 |
| **Merge Sort** | 10000 | random | 0.00966 |
| **Quick Sort** | 10000 | random | 0.00800 |
| **Insertion Sort** | 10000 | sorted | 0.00038 |
| **Merge Sort** | 10000 | sorted | 0.00605 |
| **Quick Sort** | 10000 | sorted | 0.00626 |
| **Insertion Sort** | 10000 | reverse | 1.61108 |
| **Merge Sort** | 10000 | reverse | 0.00684 |
| **Quick Sort** | 10000 | reverse | 0.00526 |

---

## 2. Analysis and Theory Alignment

### Insertion Sort
* **Theory:** Average/Worst Case $O(n^2)$, Best Case $O(n)$.
* **Observation:** The data shows that for **random** and **reverse** sets, the time increased significantly as the size grew to 10,000 (reaching 1.61s). However, for **sorted** data, it remained incredibly fast (0.00038s), which perfectly demonstrates the $O(n)$ best-case theory.

### Merge Sort
* **Theory:** Consistent $O(n \log n)$.
* **Observation:** Merge Sort provided very stable times across all data types. Even at 10,000 elements, it never exceeded 0.01 seconds, making it far superior to Insertion Sort for large random datasets.

### Quick Sort
* **Theory:** Average $O(n \log n)$, Worst Case $O(n^2)$.
* **Observation:** In this test, Quick Sort was generally the fastest for random data.
* **Worst-Case Note:** While Quick Sort performed well here due to the pivot selection method used in the code, theory suggests it can degrade to $O(n^2)$ if the pivot repeatedly splits the array poorly (common in already sorted data without randomization).

---

## 3. Stability and In-Place Nature

| Algorithm | Stable? | In-Place? | Description |
| :--- | :--- | :--- | :--- |
| **Insertion Sort** | Yes | Yes | Maintains relative order of equal elements; requires no extra memory. |
| **Merge Sort** | Yes | No | Maintains relative order; requires $O(n)$ extra space for merging. |
| **Quick Sort** | No | Yes | Does not guarantee relative order of equal elements; sorts within the original array. |