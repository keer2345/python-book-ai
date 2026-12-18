# Python Book about AI

## Numpy, Matplotlib, Panda

- [Python 科学计算和数据科学应用：使用 Nurn.Py 、 SciPy 和 matplotlib - 2nd](scientific-computing-and-data-science-applications-with-numpy/README.md)
- [实战深度学习算法](./numpy/实战深度学习算法/README.md)

## PyTorch

- [动手学习PyTorch建模与应用](./pytorch/动手学习PyTorch建模与应用/README.md)
- [PyTorch Tutorials - Complete Beginner Course](./pytorch/pytorch_beginner_course/README.md)
- [PyTorch in One Hour](./pytorch//pytorch_in_one_hour/README.md)
- [【2027版】PyTorch 从入门到实战，通俗易懂，深度学习/人工智能/神经网络](./pytorch/pytorch_bilibili_BV1JLPaeoE4L/README.md)
- [动手学深度学习](./dive-into-deep-learning-2nd/READM.md)
- [PyTorch 实用教程 2nd](pytorch-tutorial-2nd/README.md)

## 强化学习

- [rl-from-scratch](./rl-from-scratch/README.md)

## 导入包

### numpy

```py
import numpy as np
import sympy

from scipy import linalg as la
from scipy import optimize
```

### matplotlib

```py
import matplotlib.pyplot as plt
%matplotlib inline
```

**matplotlib 中文支持**

查看系统有哪些中文字体

```py
import matplotlib.font_manager as fm

# 过滤出包含中文常见名的字体
fonts = [f.name for f in fm.fontManager.ttflist if 'CJK' in f.name or 'Hei' in f.name or 'WenQuan' in f.name]
print(fonts)
```

使用中文字体

```py
# 指定使用思源黑体（简体中文）
plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC']
# 解决负号 '-' 显示为方块的问题
plt.rcParams['axes.unicode_minus'] = False
```

### pandas

```py
import pandas as pd
```
