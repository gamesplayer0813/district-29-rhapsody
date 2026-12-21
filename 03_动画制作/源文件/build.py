from pathlib import Path
import json, math, re
import soundfile as sf
import numpy as np
from finishing import places, posts, plates

src = Path(__file__).resolve().parent
repo = src.parent.parent
art = repo/'01_设定与资料'/'人物画册'
songs = art.parent/'原声带'
out = src.parent
out.mkdir(exist_ok=True)
for name in ('逐段提示词','剪辑标记','分镜脚本'):
    (out/name).mkdir(exist_ok=True)
desc = {int(n):c for c,n in re.findall(r'!\[([^\]]+)\]\(\./预览/(\d+)-', (art/'README.md').read_text(encoding='utf-8'))}
assert len(desc)==94
cfg = {
 'OP':dict(name='开局出拳',form='动作喜剧',color='#ff957e',
   line='每次准备行礼，脚尖已经往前挪了半步。让观众比对手早半拍发现她要出拳。',
   style='Punchy Japanese 2D cel animation, brush-ink contours, two-tone shadows, arcade cyan, hot pink and sunset rust. Crisp poses, grounded weight shifts, razor-fast follow-through, comic holds.',
   detail='林燃的运动方向以从左向右为主。先看肩、髋和支撑脚，再看光焰。便利店问候响起时，留出一拍让观众自己笑。',
   cues=[[8.8,'接书包的口白'],[34,'主歌起'],[61,'猜拳副歌'],[85.4,'便利店感应器'],[89.8,'吉他重入'],[128.7,'第二次副歌'],[150.3,'编制突然缩小'],[169.8,'邀战喊声'],[193.1,'最后的副歌'],[219,'只剩女孩的声音']]),
 'BGM01':dict(name='杀死等级',form='第 65–66 章短篇',color='#f5c96e',
   line='苏小暖听不见林燃在身后喊她。可她能让那把量过整座城的尺子现身，哪怕只有一秒。',
   style='Japanese 2D theatrical anime. Ink-blue storm light, suffocating amber, bone-white highlights and hairline red ticks. Precise acting and physical weight. Hand-painted backgrounds, original clean cel effects.',
   detail='用眼镜和雨滴交代苏小暖的听觉。七发锈左轮，前两格空，第三发对准刻度尺。等级消失后，心电线仍在跳。所有界面数字留在剪辑软件里叠加。',
   cues=[[5.8,'机械声被截断'],[16.6,'弦乐加速'],[30,'高频骤收'],[64.6,'断奏留白'],[119.3,'音乐盒重现'],[128.3,'弦乐回潮'],[142,'把一秒拉长'],[154.4,'重拍蓄势'],[158.8,'闪回开始'],[180,'合唱打开'],[199.3,'断奏回归'],[239.8,'回到雨滴'],[256.8,'最后一击']]),
 'ED1':dict(name='再见以后',form='老街小品',color='#86d7b3',
   line='一碗面、一句再见、同一盏红灯。等林燃发现其实顺路，街口那点安静才有笑声。',
   style='Playful Japanese 2D cel animation on warm paper. Apricot, tomato red and mint screen-print colors. Round match cuts, snappy visual comedy and small pauses, buoyant natural acting.',
   detail='一条街上保持同一行走方向。用碗口、月亮和交通灯接圆形转场。最后笑声已经在原曲里，留给两人的眼神。',
   cues=[[8.8,'九月的风'],[26.8,'肚子叫的停顿'],[28,'再来一局'],[49.7,'拨弦间奏'],[59,'数数'],[70,'双份叉烧'],[95,'举拳'],[98,'张开手掌'],[107.3,'红灯前停顿'],[113,'忍不住笑'],[118,'灯转绿']]),
 'ED2':dict(name='不赶时间',form='终章归途',color='#9fbfff',
   line='三万张空座，二号街机前的一只空凳，一张特意留给她的椅子。最后一句「ただいま」才让空位坐满。',
   style='Hand-drawn Japanese 2D animation. Fine dark pencil, indigo shadows, ochre sunlight, luminous dust and watercolor backgrounds. Patient acting with breathing room on frame left.',
   detail='穹顶的破洞让真阳光斜着落下。白裙的擦痕在左肩，林燃的旧疤在右掌。让座椅一直占据画面左侧，归家时再填满。',
   cues=[[1.5,'第一口气'],[11.3,'弦乐抬起'],[22,'三万空座'],[39.5,'第一次归途副歌'],[60.4,'吉他间奏'],[79.8,'没有数字的天空'],[99,'窗玻璃'],[117.4,'第二次归途副歌'],[139,'无词和声'],[157.5,'器乐接力'],[189.7,'乐队收住'],[195,'我回来了']])
}
filemap={'BGM01':'bgm'}
def stamp(t):
    v=round(t*100)
    return f'{v//6000:02d}:{v//100%60:02d}' + (f'.{v%100:02d}' if v%100 else '')
def srtstamp(t):
    v=round(t*1000)
    return f'00:{v//60000:02d}:{v//1000%60:02d},{v%1000:03d}'
def put(p,s):
    p.write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
for lang in ['中文','日文']:
    cues=[f'{i}\n{srtstamp(a)} --> {srtstamp(b)}\n{(jp or cn) if lang=="日文" else cn}' for i,(a,b,cn,jp) in enumerate(plates,1)]
    put(out/'剪辑标记'/('BGM01-画内字-'+lang+'.srt'),'\n\n'.join(cues))
def wave(path):
    sig,rate=sf.read(path,dtype='float32')
    length=len(sig)/rate
    width=800
    cut=len(sig)//width
    levels=np.sqrt(np.mean(sig[:cut*width].reshape(width,-1)**2,axis=1))
    return length, np.clip((levels/np.percentile(levels,99))**0.64*98,3,100).astype(int).tolist()
refs={}
def ref(n):
    if n not in refs:
        asset,=list((art/'图').glob(f'{n:02d}-*.webp'))
        refs[n]=dict(file=asset.name,name=desc[n].split(' · ')[0],caption=desc[n].split('。')[0])
    return refs[n]
tracks=[]
for key, spec in cfg.items():
    path,=list(songs.glob('* - '+key+'.mp3'))
    total,levels=wave(path)
    clips=json.loads((src/(filemap.get(key,key.lower())+'.json')).read_text(encoding='utf-8-sig'))
    assert len(clips)==len(places[key])
    title=path.stem.rsplit(' - ',1)[0]
    md=[f'# {key}　{title}',f'{spec["form"]}　/　原曲 {stamp(total)}　/　{len(clips)} 段',spec['line'],spec['detail'],
        '## 剪辑提示','参考图依次放入 Reference，在 Precision 下设定 16:9 和下列生成时长。每段提示词中的秒数都从零开始。原曲从头到尾只铺一次，关闭生成片段声音。下文的时间码对应成片。']
    (out/'逐段提示词'/key).mkdir(exist_ok=True)
    if math.ceil(total)>total:
        md.append(f'最后一段只剪去尾部 {math.ceil(total)-total:.2f} 秒余量，不变速。')
    if key=='BGM01':
        md.append('画内字定位轨　[中文版](../剪辑标记/BGM01-画内字-中文.srt)　/　[日文版](../剪辑标记/BGM01-画内字-日文.srt)　·　选择一种语言用于后期，最后一条是可选对白。')
    if (src/(key+'.md')).exists():
        md.append((src/(key+'.md')).read_text(encoding='utf8'))
    md+=['## 导听点','　/　'.join(stamp(time)+' '+label for time,label in spec['cues'])]
    subs=[]
    now=0
    for idx,item in enumerate(clips,1):
        code=f'{key}-{idx:02d}'
        ids=item['refs']
        assert 1<=len(ids)<=10 and len(set(ids))==len(ids), (code,ids)
        images=[ref(n) for n in ids]
        names='　·　'.join(f'@image{j}　[{z["file"]}](../../01_设定与资料/人物画册/图/{z["file"]})（{z["name"]}）' for j,z in enumerate(images,1))
        dur=sum(x[0] for x in item['shots'])
        assert 3<=dur<=45 and now+dur<=math.ceil(total)
        end=min(total,now+dur)
        md += [f'## {code}　{item["title"]}',f'**{stamp(now)} – {stamp(end)}**　/　生成 {dur} 秒',names]
        note=item.get('post',posts.get(key,{}).get(idx,''))
        if note: md += ['后期　'+note]
        md+=['| 镜号 | 原曲时间 | 画面 |','| --- | --- | --- |']
        lines=[spec['style'],places[key][idx-1],'16:9. Use portraits for character design only. Recompose for widescreen. Animate real movement. Keep identities consistent. Clean picture without captions or titles. Silent footage for an external score.']
        shotlist=[]
        at=0
        for k,(d,cn,en) in enumerate(item['shots'],1):
            assert isinstance(d,int) and d>0 and cn.strip() and en.strip()
            label=f'{code}.{k:02d}'
            a,b=now+at,min(total,now+at+d)
            assert b>a
            lines.append(f'Shot {k} ({at}-{at+d}s): {en}')
            subs.append(f'{len(subs)+1}\n{srtstamp(a)} --> {srtstamp(b)}\n{label}　{cn}')
            md.append(f'| {label} | {stamp(a)} – {stamp(b)} | {cn} |')
            shotlist.append(dict(start=a,end=b,name=cn,code=label))
            at+=d
        if end<now+dur:
            lines.append('Let the last pose settle for the final second as a trim handle.')
        prompt='\n'.join(lines)
        mentions={int(n) for n in re.findall(r'@image(\d+)',prompt)}
        assert mentions==set(range(1,len(ids)+1)), (code,ids,mentions)
        put(out/'逐段提示词'/key/(code+'.txt'),prompt)
        md+=['~~~text',prompt,'~~~']
        item.update(code=code,start=now,end=end,dur=dur,shots=shotlist,prompt=prompt,post=note)
        now+=dur
    assert now==math.ceil(total)
    put(out/'剪辑标记'/(key+'.srt'),'\n\n'.join(subs))
    mdout=[]
    for i,line in enumerate(md):
        if i and not ((line.startswith('|') and md[i-1].startswith('|')) or md[i-1]=='~~~text' or line=='~~~'): mdout.append('')
        mdout.append(line)
    put(out/'分镜脚本'/(key+'.md'),'\n'.join(mdout))
    tracks.append(dict(key=key,title=title,file=path.name,clips=clips,length=total,wave=levels,nshots=len(subs),**spec))
    print(key,stamp(total),len(clips),'clips',len(subs),'shots',max(len(c['prompt'].split()) for c in clips),'words max')
payload=dict(tracks=tracks,refs=refs)
html=(src/'panel.html').read_text(encoding='utf8')
put(out/'动画分镜台.html',html.replace('/*PAYLOAD*/null',json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')))
totalclips=sum(len(t['clips']) for t in tracks)
totalshots=sum(t['nshots'] for t in tracks)
info=(src/'guide.md').read_text(encoding='utf8').replace('__NC__',str(totalclips)).replace('__NS__',str(totalshots)).replace('__NR__',str(len(refs)))
put(out/'使用说明.md',info.replace('(../README.md)','(./README.md)'))
print('Totals:',totalclips,totalshots,len(refs))
