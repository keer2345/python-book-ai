# Python Book about AI

- [Numpy, Matplotlib, Panda](./numpy/README.md)

- [PyTorch](./pytorch/README.md)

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
