"""Redraw the author's Figure 8 from the unchanged rounded Table 23 values.

The original image clips the rightmost x-axis label. These are technical
scenario quantiles, not experimental confidence intervals. No source curves
or third-party images are reproduced here.
"""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator

ROOT = Path(__file__).resolve().parents[1]
data = {
    'table': 23, 'figure': 8, 'scenario_count': 400,
    'unit': 'g Maltose je g eingesetztes Mehl',
    'rounding': 'Unchanged five-decimal values reported in Table 23',
    'interpretation': 'Quantiles of technical image scenarios; not experimental confidence intervals',
    'rows': [
        {'model': 'Exponential', 'label': 'E', 'q025': .01553, 'median': .01913, 'q975': .02341},
        {'model': 'Weibull', 'label': 'W', 'q025': .01966, 'median': .02461, 'q975': .03058},
    ]
}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 22})
fig, ax = plt.subplots(figsize=(15.65, 7.07), dpi=100)
fig.subplots_adjust(left=.14, right=.935, bottom=.22, top=.86)
for y, row, color in zip([1, 0], data['rows'], ['#205f89', '#bb7924']):
    ax.errorbar(row['median'], y,
                xerr=[[row['median']-row['q025']], [row['q975']-row['median']]],
                fmt='o', color=color, linewidth=3.3, markersize=10,
                capsize=13, capthick=3.3)
ax.set_yticks([1, 0], ['E', 'W'])
ax.set_ylim(-.65, 1.65)
ax.set_xlim(.014, .032)
ax.xaxis.set_major_locator(FixedLocator([.014 + .002*i for i in range(10)]))
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:.3f}'.rstrip('0').replace('.', ',')))
ax.grid(axis='x', color='#dddddd', alpha=.55)
ax.set_axisbelow(True)
ax.set_xlabel('Später RMSE / g je g eingesetztes Mehl', labelpad=20)
ax.set_title('400 technische Szenarien für Shintani A', pad=23, fontsize=27)
for name in ['top', 'right']:
    ax.spines[name].set_visible(False)
for name in ['left', 'bottom']:
    ax.spines[name].set_color('#777777')
ax.tick_params(axis='both', labelsize=23)
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for artist in [*ax.get_xticklabels(), *ax.get_yticklabels(), ax.xaxis.label, ax.title]:
    box = artist.get_window_extent(renderer)
    assert 0 <= box.x0 < box.x1 <= fig.bbox.width
    assert 0 <= box.y0 < box.y1 <= fig.bbox.height
(ROOT/'abbildungen').mkdir(exist_ok=True)
fig.savefig(ROOT/'abbildungen/Abbildung_8_Quantile.png', dpi=100, facecolor='white')
plt.close(fig)
(ROOT/'nachweise/Abbildung_8_Werte.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
print('Abbildung 8: sechs unveraenderte Tabellenwerte; alle Beschriftungen innerhalb der Bildflaeche.')
