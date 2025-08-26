import pandas as pd
import numpy as np

data = pd.DataFrame({
    'A': ['foo', '', '   ', 'bar', np.nan, 'baz', '   qux   '],
    'B': ['   ', 'hello', '', 'world', '   ', np.nan, ''],
    'C': [1, 2, '', '   ', np.nan, 5, '']
})

print("Before replace:")
print(data)

data.replace(r'^\s*$', np.nan, regex=True, inplace=True)

print("\nAfter replace:")
print(data)
