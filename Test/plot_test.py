# -*- coding: utf-8 -*-
"""
>>> from pycm import *
>>> from matplotlib import pyplot as plt
>>> import numpy as np
>>> import seaborn as sns
>>> y_act = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2]
>>> y_pre = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 2, 0, 1, 2, 2, 2, 2]
>>> cm = ConfusionMatrix(y_act, y_pre)
>>> ax = cm.plot()
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xlabel()
'Predicted Classes'
>>> ax.get_ylabel()
'Actual Classes'
>>> ax.get_xticks()
array([0, 1, 2])
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> ax.get_yticks()
array([0, 1, 2])
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True)
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(one_vs_all=True)
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(one_vs_all=True, class_name=0)
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '~')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(title="test")
>>> ax.get_title()
'test'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(number_label=True)
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[Text(0, 0, '9'), Text(1, 0, '3'), Text(2, 0, '0'), Text(0, 1, '3'), Text(1, 1, '5'), Text(2, 1, '1'), Text(0, 2, '1'), Text(1, 2, '1'), Text(2, 2, '4')]
>>> ax = cm.plot(cmap=plt.cm.Blues)
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True, one_vs_all=True, class_name=1)
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0, 0, '1'), Text(1, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '1'), Text(0, 1, '~')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True, number_label=True)
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[Text(0, 0, '0.75'), Text(1, 0, '0.25'), Text(2, 0, '0.0'), Text(0, 1, '0.33333'), Text(1, 1, '0.55556'), Text(2, 1, '0.11111'), Text(0, 2, '0.16667'), Text(1, 2, '0.16667'), Text(2, 2, '0.66667')]
>>> ax = cm.plot(normalized=True, one_vs_all=True, class_name=1, number_label=True)
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0, 0, '1'), Text(1, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0, '1'), Text(0, 1, '~')]
>>> list(ax.texts)
[Text(0, 0, '0.55556'), Text(1, 0, '0.44444'), Text(0, 1, '0.22222'), Text(1, 1, '0.77778')]
>>> ax = cm.plot(plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xlabel()
'Predicted Classes'
>>> ax.get_ylabel()
'Actual Classes'
>>> ax.get_xticks()
array([0.5, 1.5, 2.5])
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> ax.get_yticks()
array([0.5, 1.5, 2.5])
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(one_vs_all=True, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(one_vs_all=True, class_name=0, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '~')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(title="test", plot_lib='seaborn')
>>> ax.get_title()
'test'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(number_label=True, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[Text(0.5, 0.5, '9'), Text(1.5, 0.5, '3'), Text(2.5, 0.5, '0'), Text(0.5, 1.5, '3'), Text(1.5, 1.5, '5'), Text(2.5, 1.5, '1'), Text(0.5, 2.5, '1'), Text(1.5, 2.5, '1'), Text(2.5, 2.5, '4')]
>>> ax = cm.plot(cmap=plt.cm.Blues, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True, one_vs_all=True, class_name=1, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0.5, 0, '1'), Text(1.5, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '1'), Text(0, 1.5, '~')]
>>> list(ax.texts)
[]
>>> ax = cm.plot(normalized=True, number_label=True, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0.5, 0, '0'), Text(1.5, 0, '1'), Text(2.5, 0, '2')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '0'), Text(0, 1.5, '1'), Text(0, 2.5, '2')]
>>> list(ax.texts)
[Text(0.5, 0.5, '0.75'), Text(1.5, 0.5, '0.25'), Text(2.5, 0.5, '0.0'), Text(0.5, 1.5, '0.33333'), Text(1.5, 1.5, '0.55556'), Text(2.5, 1.5, '0.11111'), Text(0.5, 2.5, '0.16667'), Text(1.5, 2.5, '0.16667'), Text(2.5, 2.5, '0.66667')]
>>> ax = cm.plot(normalized=True, one_vs_all=True, class_name=1, number_label=True, plot_lib='seaborn')
>>> ax.get_title()
'Confusion Matrix (Normalized)'
>>> ax.get_xticklabels()
[Text(0.5, 0, '1'), Text(1.5, 0, '~')]
>>> list(ax.get_yticklabels())
[Text(0, 0.5, '1'), Text(0, 1.5, '~')]
>>> list(ax.texts)
[Text(0.5, 0.5, '0.55556'), Text(1.5, 0.5, '0.44444'), Text(0.5, 1.5, '0.22222'), Text(1.5, 1.5, '0.77778')]
>>> crv = Curve(actual_vector = np.array([1, 1, 2, 2]), probs = np.array([[0.1, 0.9], [0.4, 0.6], [0.35, 0.65], [0.8, 0.2]]), classes=[2, 1])
>>> crv.plot(colors=['c'])
Traceback (most recent call last):
        ...
pycm.errors.pycmPlotError: The number of colors does not match the number of classes.
>>> crv.plot(markers=['*'])
Traceback (most recent call last):
        ...
pycm.errors.pycmPlotError: The number of markers does not match the number of classes.
>>> ax = crv.plot(classes=[1])
>>> ax.get_figure()._suptitle.get_text()
'FPR per TPR'
>>> ax.get_xlabel() == crv.plot_x_axis
True
>>> ax.get_ylabel() == crv.plot_y_axis
True
>>> ax = crv.plot(area=True)
>>> ax.get_figure()._suptitle.get_text() == crv.title
True
>>> ax.get_xlabel() == crv.plot_x_axis
True
>>> ax.get_ylabel() == crv.plot_y_axis
True
>>> ax.get_legend().get_texts()[0]
Text(0, 0, '2(area=0.750)')
>>> ax.get_legend().get_texts()[1]
Text(0, 0, '1(area=0.750)')
>>> ax = crv.plot(colors=['r', 'g'])
>>> ax.get_figure()._suptitle.get_text() == crv.title
True
>>> ax.get_xlabel() == crv.plot_x_axis
True
>>> ax.get_ylabel() == crv.plot_y_axis
True
>>> ax.get_lines()[0].get_color()
'r'
>>> ax.get_lines()[1].get_color()
'g'
>>> ax = crv.plot(markers=['+', '*'])
>>> ax.get_figure()._suptitle.get_text() == crv.title
True
>>> ax.get_xlabel() == crv.plot_x_axis
True
>>> ax.get_ylabel() == crv.plot_y_axis
True
>>> ax.get_lines()[0].get_marker()
'+'
>>> ax.get_lines()[1].get_marker()
'*'
>>> cm = ConfusionMatrix(y_act, y_pre, metrics_off=True)
>>> ax = cm.plot()
>>> ax.get_title()
'Confusion Matrix'
>>> ax.get_xlabel()
'Predicted Classes'
>>> ax.get_ylabel()
'Actual Classes'
>>> ax.get_xticks()
array([0, 1, 2])
>>> ax.get_xticklabels()
[Text(0, 0, '0'), Text(1, 0, '1'), Text(2, 0, '2')]
>>> ax.get_yticks()
array([0, 1, 2])
>>> list(ax.get_yticklabels())
[Text(0, 0, '0'), Text(0, 1, '1'), Text(0, 2, '2')]
>>> list(ax.texts)
[]
>>> plt.close('all')
>>> matrix = {0: {0: 1, 1: 2}, 1: {0: 0, 1: 5}}
>>> cm = ConfusionMatrix(matrix=matrix, digit=2)
>>> for plot_lib in ('matplotlib', 'seaborn'):
...     ax = cm.plot(normalized=True, number_label=True, plot_lib=plot_lib)
...     print([text.get_text() for text in ax.texts])
...     plt.close(ax.figure)
['0.33', '0.67', '0.0', '1.0']
['0.33', '0.67', '0.0', '1.0']
>>> cm.to_array(normalized=True)
array([[0.33333, 0.66667],
       [0.     , 1.     ]])
>>> for plot_lib in ('matplotlib', 'seaborn'):
...     ax = cm.plot(normalized=True, one_vs_all=True, class_name=0, number_label=True, plot_lib=plot_lib)
...     print([text.get_text() for text in ax.texts])
...     plt.close(ax.figure)
['0.33', '0.67', '0.0', '1.0']
['0.33', '0.67', '0.0', '1.0']
>>> cm.digit = 0
>>> for plot_lib in ('matplotlib', 'seaborn'):
...     ax = cm.plot(normalized=True, number_label=True, plot_lib=plot_lib)
...     print([text.get_text() for text in ax.texts])
...     plt.close(ax.figure)
['0.0', '1.0', '0.0', '1.0']
['0.0', '1.0', '0.0', '1.0']
>>> for plot_lib in ('matplotlib', 'seaborn'):
...     ax = cm.plot(number_label=True, plot_lib=plot_lib)
...     print([text.get_text() for text in ax.texts])
...     plt.close(ax.figure)
['1', '2', '0', '5']
['1', '2', '0', '5']
>>> cm = ConfusionMatrix(matrix=matrix)
>>> ax = cm.plot(normalized=True, number_label=True)
>>> [text.get_text() for text in ax.texts]
['0.33333', '0.66667', '0.0', '1.0']
>>> plt.close(ax.figure)
>>> cm = ConfusionMatrix(matrix={0:{0:13,1:2,2:5},1:{0:1,1:10,2:6},2:{0:2,1:0,2:9}})
>>> ax = cm.plot_CI(alpha=0.05, param="TPR", number_label=True)
>>> [tick.get_text() for tick in ax.get_yticklabels()]
['0', '1', '2']
>>> len(ax.texts)
3
>>> for row, label in enumerate(cm.classes):
...     np.testing.assert_allclose(ax.lines[row].get_xdata(), cm.CI('TPR')[label][1])
...     np.testing.assert_array_equal(ax.lines[row].get_ydata(), [row, row])
>>> np.testing.assert_allclose(ax.lines[-1].get_xdata(), [13/20, 10/17, 9/11])
>>> assert ax.get_xlim()[1] > cm.CI('TPR')[2][1][1] > 1
>>> plt.close(ax.figure)
>>> cm.relabel({0: "Z", 1: "A", 2: "B"})
>>> ax = cm.plot_CI("tpr", alpha=0.01, one_sided=True, binom_method="wilson")
>>> [tick.get_text() for tick in ax.get_yticklabels()]
['Z', 'A', 'B']
>>> np.testing.assert_allclose(ax.lines[0].get_xdata(), cm.CI("TPR", 0.01, True, "wilson")["Z"][1])
>>> plt.close(ax.figure)
>>> ax = cm.plot_CI("Overall ACC", binom_method="agresti-coull")
>>> np.testing.assert_allclose(ax.lines[0].get_xdata(), cm.CI("Overall ACC", binom_method="agresti-coull")[1])
>>> np.testing.assert_allclose(ax.lines[-1].get_xdata(), [cm.Overall_ACC])
>>> plt.close(ax.figure)
>>> cm = ConfusionMatrix(matrix={0:{0:0,1:0},1:{0:2,1:1}})
>>> ax = cm.plot_CI("TPR")
>>> np.testing.assert_allclose(ax.lines[-1].get_xdata(), [np.nan, 1/3])
>>> np.testing.assert_array_equal(ax.lines[0].get_ydata(), [1, 1])
>>> plt.close(ax.figure)
>>> cm = ConfusionMatrix(matrix={0:{0:1,1:0},1:{0:0,1:1}})
>>> ax = cm.plot_CI("TPR", binom_method="wilson")
>>> np.testing.assert_allclose(ax.lines[0].get_xdata(), cm.CI("TPR", binom_method="wilson")[0][1])
>>> plt.close(ax.figure)
"""
