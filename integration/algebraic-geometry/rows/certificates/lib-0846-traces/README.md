# Reconstruction of the finite Frobenius trace comparison

The two files whose names begin with original are byte copies of the rank partition and trace receipts in the supplied GHOSTS AND BSD run B. The remaining files are an independent implementation and its outputs. The rank labels are inputs to the finite comparison. The program independently reconstructs the twist cohort, integer bin endpoints, the split-prime list, and every trace and count.

Run the following in this directory. Multiple OpenMP threads are optional.

```sh
g++ -O3 -std=c++17 -fopenmp recount.cpp -o recount
python verify.py edges | OMP_NUM_THREADS=4 ./recount > recount.txt
python verify.py
python prime_lines.py
```

The trace comparison covers 2,038,119,717 curve–prime pairs and 63 bins on 425 signed twists. The independent small-prime check directly counts points on the two original plane-curve models for every prime of norm at most 2,000 in its listed parameter rectangle.
