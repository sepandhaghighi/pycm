"""
Sparse output after relabeling does not depend on whether it was printed earlier.

>>> from contextlib import redirect_stdout
>>> from io import StringIO
>>> from pycm import ConfusionMatrix
>>> def sparse_output(cm):
...     with redirect_stdout(StringIO()) as output:
...         cm.print_matrix(sparse=True)
...         cm.print_normalized_matrix(sparse=True)
...     return output.getvalue()
>>> cm = ConfusionMatrix([0, 1, 1], [0, 0, 1])
>>> before = sparse_output(cm)
>>> cm.relabel({0: "cat", 1: "dog"})
>>> expected = ConfusionMatrix(["cat", "dog", "dog"], ["cat", "cat", "dog"])
>>> sparse_output(cm) == sparse_output(expected)
True
"""
