from pathlib import Path
from html import escape
import json,re
from grasp_figure import grasp_figure
ROOT=Path(__file__).resolve().parents[1]
CONTENT=json.loads((ROOT/'editorial/content.json').read_text())
SCORES=[96.56,99.65,99.79,86.97,99.85]
RANKS=[1,2,1,1,2]
PR='https://ncn2zo0abtur.feishu.cn/wiki/TM3Sw0pQBiEn7rkhRtacHJj9n5d'
OFFICIAL='https://mp.weixin.qq.com/s/xrTrxnZLeUneyXxDafq5zw'
for lang,c in CONTENT.items():
 zh=lang=='zh'
 host='../../' if zh else '../'
 prefix='../' if zh else ''
 header=(ROOT/'editorial/header.html').read_text().replace('__HOST__',host).replace('__LANG_LINK__','../' if zh else 'zh/').replace('__LANG_LABEL__','English' if zh else '中文')
 def paras(items):return '\n'.join('<p>'+escape(p)+'</p>' for p in items)
 def section(id,title,body):return f'<section class="reading" id="{id}">\n<h2>{escape(title)}</h2>\n{paras(body)}\n</section>'
 def video(src,poster,title,caption):return f'''<figure class="wide film">
<video controls muted playsinline preload="metadata" poster="{prefix}{poster}" aria-label="{escape(title)}"><source src="{prefix}{src}" type="video/mp4"></video>
<figcaption><strong>{escape(title)}</strong><span>{escape(caption)}</span></figcaption>
</figure>'''
 diagram=(ROOT/f'editorial/method-{lang}.html').read_text()
 diagram=re.sub(r'<figcaption class="blog-figure-caption">.*?</figcaption>','<figcaption class="blog-figure-caption">'+escape(c['methodCaption'])+'</figcaption>',diagram,flags=re.S)
 diagram=diagram.replace('持续进化的仿真策略 / 方法示意','SimWorld 策略流程').replace('SELF-EVOLVING SIMULATION POLICY / METHOD SCHEMATIC','SIMWORLD POLICY LOOP')
 labels=['演示','概述','研究动机','方法','任务','真实世界执行','实验结果','持续进化','技术报告'] if zh else ['In action','Overview','Motivation','Method','Tasks','Real-world execution','Results','Continual evolution','Technical report']
 ids=['showreel','overview','motivation','method','tasks','real-world','results','evolution','report']
 nav=''.join(f'<a href="#{id}">{escape(label)}</a>' for id,label in zip(ids,labels))
 toc=f'<nav class="contents" aria-label="{"文章目录" if zh else "Article sections"}"><button class="contents-toggle" type="button" aria-expanded="false" aria-controls="section-links">{"本文目录" if zh else "On this page"}<span aria-hidden="true">＋</span></button><div id="section-links"><span class="contents-label">{"本文内容" if zh else "In this article"}</span>{nav}</div></nav>'
 bars='\n'.join(f'<div class="score-row"><span>{escape(label)}</span><div class="score-track"><i style="width:{score}%"></i></div><strong>{score:.2f}</strong><small>{"第"+str(rank)+"名" if zh else "#"+str(rank)}</small></div>' for label,score,rank in zip(c['scoreLabels'],SCORES,RANKS))
 links=f'<a href="{OFFICIAL}">{"官方周榜" if zh else "Official weekly post"}</a> · <a href="{PR}">{"快照来源" if zh else "Snapshot source"}</a>'
 results=f'<section class="reading" id="results"><h2>{escape(c["resultsTitle"])}</h2>\n{paras(c["results"][:1])}\n<div class="score-chart">{bars}</div>\n<p class="caption">{escape(c["scoreNote"])} {links}</p>\n{paras(c["results"][1:])}\n<h3>{escape(c["diagnosticTitle"])}</h3>\n{paras(c["diagnostic"])}</section>'
 pieces=[
 f'''<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}" data-theme="dark">
<head>
<meta charset="utf-8">
<script>try {{ if (localStorage.getItem('mxi-theme') === 'light') document.documentElement.dataset.theme = 'light'; }} catch (_) {{}}</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(c['subtitle'])}">
<meta name="theme-color" content="#000000">
<link rel="canonical" href="https://mxiteam.github.io/simworld/{'zh/' if zh else ''}">
<link rel="alternate" hreflang="en" href="https://mxiteam.github.io/simworld/">
<link rel="alternate" hreflang="zh-CN" href="https://mxiteam.github.io/simworld/zh/">
<link rel="icon" href="{host}assets/mxi-logo.png" type="image/png">
<title>Simulation World as Policy — MXI Research</title>
<link rel="stylesheet" href="{host}assets/styles.c7ca676ddd0a.css">
<link rel="stylesheet" href="{prefix}diagram.css">
<link rel="stylesheet" href="{prefix}article.css?v=2">
<link rel="stylesheet" href="{prefix}grasp-study.css?v=1">
</head>
<body class="research-article">
<a class="skip-link" href="#top">{'跳到正文' if zh else 'Skip to content'}</a>
{header}
<main id="top">
{toc}
<div class="wide article-head">
<div class="edition"><span>MXI Research</span><span>{'2026 年 11 月' if zh else 'November 2026'}</span></div>
<div class="hero-title-row"><h1><span class="project-name"><b>MXI</b>-SimWorld:</span> Simulation World as Policy</h1></div>
</div>''',
 '<section id="showreel" aria-label="'+('演示' if zh else 'In action')+'">'+video('media/pr/desktop-rehearsal.mp4?v=en-20261130','media/pr/desktop-rehearsal.jpg?v=en-20261130',c['heroTitle'],c['heroCaption'])+'</section>',
 '<section class="reading introduction" id="overview">'+paras(c['intro'])+f'<div class="article-links"><a href="{prefix}resources/technical-report.pdf">{"技术报告" if zh else "Technical report"} ↗</a><a href="https://github.com/MXITeam/simulation-world-as-policy">GitHub ↗</a></div></section>',
 section('motivation',c['motivationTitle'],c['motivation']),
 section('method',c['methodTitle'],c['method']),'<div class="method-figure">'+diagram+'</div>',
 '<div class="reading continuation">'+paras(c['reconstruction'])+'</div>',
 video('media/experiment-assets/native_action_rgb_comparison.mp4','media/experiment-assets/swap-airplane-comparison.jpg',c['reconTitle'],c['reconCaption']),
 section('tasks',c['tasksTitle'],c['tasks']),
 video('media/videos/tower-execution.mp4','media/videos/tower-execution.jpg',c['towerTitle'],c['towerCaption']),
 section('real-world',c['realTitle'],c['real']),
 video('media/pr/pouring-sim2real.mp4','media/pr/pouring-sim2real.jpg',c['realVideoTitle'],c['realVideoCaption']),
 results,
 grasp_figure(prefix,zh,c["diagnosticCaption"]),
 section('evolution',c['evolutionTitle'],c['evolution']),
 f'''<div class="reading report-note" id="report"><a href="{prefix}resources/technical-report.pdf">{escape(c['reportLabel'])}</a><p>{escape(c['reportNote'])}</p></div>
<footer class="reading blog-footer"><span>MXI · Simulation World as Policy</span><a href="#top">{'返回顶部' if zh else 'Back to top'}</a></footer>
</main>
<script src="{prefix}app.js?v=60" defer></script>
<script src="{prefix}article.js?v=2" defer></script>
<script src="{prefix}grasp-study.js?v=1" defer></script>
</body>
</html>'''
 ]
 path=ROOT/('zh/index.html' if zh else 'index.html')
 path.write_text('\n'.join(pieces)+'\n')
 print(path)
