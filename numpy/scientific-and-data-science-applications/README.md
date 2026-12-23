# Python 科学计算和数据科学应用：使用 Nurn.Py 、 SciPy 和 matplotlib - 2nd

**Numerical Python: Scientific Computing and Data Science Applications with NumPy, SciPy and matplotlib, Second Edition**

> Author: Robert Johansson <br/>
> Translator: 黄强<br/>
> ISBN: 9787302552802<br/>
> Year: 2020<br/>

![](./notebooks/images/2026-12-07_13-09-07.png)

## 目录

0. 前言
1. 科学计算介绍
2. [向量、矩阵和多维数组](./notebooks/ch02.ipynb)
3. [符号计算](./notebooks/ch03.ipynb)
4. [绘图和可视化](./notebooks/ch04.ipynb)
5. [方程求解](./notebooks/ch05.ipynb)
6. [优化](./notebooks/ch06.ipynb)
7. [插值](./notebooks/ch07.ipynb)
8. [积分](./notebooks/ch08.ipynb)

## 模块导入

### 基本导入

#### numpy

```py
import numpy as np
import sympy

from scipy import linalg as la
from scipy import optimize
```

#### matplotlib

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

#### pandas

```py
import pandas as pd
```
