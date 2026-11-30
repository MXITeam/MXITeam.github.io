"""Display the published diagnostic frames with accessible, bilingual comparison UI.

SVG viewports expose each original panel without changing its experimental pixels.
The source contact sheet is 1600 x 786; each viewport is 348 x 270.
"""
from html import escape


def grasp_figure(prefix, zh, caption):
    source = prefix + 'media/pr/grasp-outcomes.png'
    cases = [
        ('agree-success', 'Both succeed', '都成功', '0 mm', '50 g', True, True,
         'Both scenes retain the airplane after the grasp.', '两种场景中，飞机都被夹持。'),
        ('agree-failure', 'Both fail', '都失败', '−60 mm', '50 g', False, False,
         'Neither scene retains the airplane after the grasp.', '两种场景中，飞机都未被夹持。'),
        ('false-success', 'False success', '误判成功', '−10 mm', '300 g', False, True,
         'The reconstruction retains the airplane; the source proxy does not.', '重建场景中飞机被夹持，但近似源场景中未被夹持。'),
        ('false-failure', 'False failure', '误判失败', '−40 mm', '300 g', True, False,
         'The source proxy retains the airplane; the reconstruction does not.', '近似源场景中飞机被夹持，但重建场景中未被夹持。'),
    ]
    title = '抓取结果：预测与执行的对照' if zh else 'Comparing grasp outcomes'
    subtitle = '相同机器人指令 · 近似源场景与 RGB-D 重建' if zh else 'Matched robot commands · source proxy and RGB-D reconstruction'
    tabs, panels = [], []
    for i, (key, en, cn, offset, mass, native, twin, detail_en, detail_zh) in enumerate(cases):
        label = cn if zh else en
        tabs.append(f'<button type="button" id="grasp-tab-{key}" data-grasp-case="{key}" aria-controls="grasp-panel-{key}">{label}</button>')
        frames = []
        for j, (name, sub, held) in enumerate([
            ('近似源场景' if zh else 'Source proxy', '对照执行' if zh else 'Reference execution', native),
            ('RGB-D 重建' if zh else 'RGB-D reconstruction', 'W2 预测' if zh else 'W2 prediction', twin),
        ]):
            outcome = ('夹持成功' if held else '夹持失败') if zh else ('Object retained' if held else 'Object not retained')
            x = [15, 419, 824, 1228][i]
            y = [104, 402][j]
            frames.append(f'''<figure class="grasp-view">
<div class="grasp-view-heading"><div><h4>{name}</h4><span>{sub}</span></div><span class="grasp-outcome {'retained' if held else 'released'}"><b aria-hidden="true">{'✓' if held else '×'}</b>{outcome}</span></div>
<svg class="grasp-frame" viewBox="{x} {y} 348 270" role="img" aria-labelledby="grasp-image-{key}-{j}"><title id="grasp-image-{key}-{j}">{escape(label + ' · ' + name + ' · ' + outcome)}</title><image href="{source}" width="1600" height="786"/></svg>
</figure>''')
        agreement = ('预测一致' if native == twin else '预测不一致') if zh else ('Prediction agrees' if native == twin else 'Prediction disagrees')
        panels.append(f'''<section class="grasp-panel" id="grasp-panel-{key}" aria-labelledby="grasp-tab-{key}">
<div class="grasp-parameters"><span>{'选定案例' if zh else 'Selected case'}</span><dl><div><dt>{'偏移量' if zh else 'Offset'}</dt><dd>{offset}</dd></div><div><dt>{'质量' if zh else 'Mass'}</dt><dd>{mass}</dd></div></dl></div>
<div class="grasp-pair">{''.join(frames)}</div>
<div class="grasp-finding {'agreement' if native == twin else 'disagreement'}"><strong>{agreement}</strong><p>{detail_zh if zh else detail_en}</p></div>
</section>''')
    return f'''<figure class="wide grasp-study" id="grasp-outcomes" data-grasp-study>
<div class="grasp-heading"><div><span class="grasp-kicker">{'配对重放诊断' if zh else 'Paired replay diagnostic'}</span><h3>{title}</h3><p>{subtitle}</p></div></div>
<div class="grasp-shell">
<div class="grasp-tabs" aria-label="{'选择抓取案例' if zh else 'Choose a grasp case'}">{''.join(tabs)}</div>
{''.join(panels)}
<div class="grasp-source"><span>{'保留原始实验帧' if zh else 'Original experimental frames'}</span><a href="{source}">{'查看完整对照图' if zh else 'View all four cases'}</a></div>
</div>
<figcaption>{escape(caption)}</figcaption>
</figure>'''
