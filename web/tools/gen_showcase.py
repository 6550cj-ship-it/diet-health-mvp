import json,os,urllib.request,re
d=json.load(open('/workspace/mvp_sample.json'))
for m in d['plan']['meals']:
    for it in m['items']: it.pop('source',None)
d.pop('catalog',None)
data=json.dumps(d,ensure_ascii=False)
brief="""设计简报（来自团队调研）：
- 布局借鉴 OpenNutriTracker 思路（只借鉴布局，不拷代码）：顶部热量环形进度显示「目标 / 配餐合计」，下面三大营养素（碳水/脂肪/蛋白质）进度条，再往下按早餐、午餐、晚餐、加餐分成餐次卡片；另加一个 BMI 卡片，带 WHO 分级刻度条和指针。
- 配色：浅绿配奶油白，暖纸色卡片质感，柔和莫奈色调点缀。
- 动效：热量环从 0 开始描边动画并数字滚动；营养素条依次填充；BMI 刻度指针滑到对应位置；餐次卡片错开淡入上浮；悬停时卡片微微浮起带阴影；整体精致克制。
- 必须支持 prefers-reduced-motion：用户关闭动画时直接显示终态。
- 页面明显位置标注「示例数据：28 岁女性，168 cm，65 kg，低活动，维持体重」，并有免责声明（估算值，非医疗建议），注明标准：BMI 按 WHO，热量按 IOM 2005，宏量按 WHO TRS 916。
- 页脚注明食物营养值为 USDA 风格公开通用值的离线演示数据。"""
prompt=f"""请写一个精美的单文件 HTML 展示页（中文界面），用于饮食健康 MVP 的演示。
硬性要求：
- 只有一个 .html 文件，HTML/CSS/JS 全部内联，不引用任何外部资源（无 CDN、无网络字体、无外部图片），离线可打开。图标用内联 SVG 或 emoji。
- 下面的 MVP 输出 JSON 原样内嵌为 const DATA，页面所有数字都从 DATA 读取并在 JS 里格式化（热量取整，克数一位小数），不要手写数字。
- 响应式：桌面两到三列网格，手机单列。
- 代码整洁，可访问性好（语义标签、对比度、aria-label）。
{brief}

MVP 输出 JSON：
{data}

只输出完整 HTML，放在一个 ```html 代码块里，不要其他解释。"""
body=json.dumps({'model':'deepseek-reasoner','messages':[{'role':'user','content':prompt}]}).encode()
req=urllib.request.Request('https://api.deepseek.com/chat/completions',data=body,headers={'Authorization':'Bearer '+os.environ['DEEPSEEK_API_KEY'],'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=900))
c=r['choices'][0]['message']['content']
m=re.search(r"```html\n(.*?)```",c,re.S)
open('diet-mvp-showcase.html','w').write(m.group(1) if m else c)
print('model',r.get('model'),'usage',json.dumps(r.get('usage')))
