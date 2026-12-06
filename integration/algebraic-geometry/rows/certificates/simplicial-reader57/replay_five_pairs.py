"""Run the retained original five-dimensional calculation with exact SymPy matrices."""
from pathlib import Path
from types import SimpleNamespace
import runpy
import sys
from sympy import Matrix,zeros
class IntegerMatrix:
    def __init__(self,rows,cols,items=None):
        self.matrix=zeros(rows,cols) if items is None else Matrix(rows,cols,items)
    def __eq__(self,other):
        return self.matrix==other.matrix
    def __setitem__(self,key,value):
        self.matrix[key]=value
    def __getitem__(self,key):
        return self.matrix[key]
    def __mul__(self,other):
        product=self.matrix*other.matrix
        return IntegerMatrix(product.rows,product.cols,list(product))
    def nrows(self):
        return self.matrix.rows
    def ncols(self):
        return self.matrix.cols
    def rank(self):
        return self.matrix.rank()
sys.modules['flint']=SimpleNamespace(fmpz_mat=IntegerMatrix)
runpy.run_path(str(Path(__file__).parent/'originals/code/five_dimensional_pairs.py'),run_name='__main__')
