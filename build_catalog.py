#!/usr/bin/env python3
"""生成汉化版角色目录 api/chibi-models.json。
来源：上游 catalog（270套服装）；角色名换中文通行译名，服装保留日文原名，
动作标签/分组全中文。模型文件共1.48GB放不进GitHub Pages(约1GB上限)，
model_url指向 xf8410/chibi-models-01..06 分仓的优化版GLB（jsDelivr分发，带CORS），界面与目录本体在博客自托管。"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
names = json.loads((HERE / 'names-zh.json').read_text(encoding='utf-8'))
src = json.loads(pathlib.Path('/tmp/catalog.json').read_text(encoding='utf-8'))['models']

GROUPS = {'Character':'角色专属','Movement':'移动','Greetings':'打招呼','Reactions':'反应',
          'Poses':'姿势','Dance':'跳舞','Activities':'日常活动'}
BASE = {
 'Idle':'待机','Walk':'走路','Run':'奔跑','Skip':'蹦跳','Wave hello':'挥手打招呼','Bow':'鞠躬',
 'Deep bow':'深鞠躬','Clap':'拍手','Come here':'过来','Celebrate':'庆祝','Happy':'开心',
 'Delighted':'喜悦','Cheer':'加油','Determined':'坚定','Shy':'害羞','Hopeful':'期待',
 'An idea':'有主意了','Hungry':'肚子饿','Arms crossed':'抱臂','Hands on hips':'叉腰',
 'Hand on heart':'手放胸口','Hands together':'双手合十','Strike a pose':'摆姿势','Look away':'看向别处',
 'Dance':'跳舞','Exasperated':'无奈','Nervous':'紧张','Read':'看书','Browse books':'翻书架',
 'Wave goodbye':'挥手告别','Sit':'坐下','Dramatic pose':'夸张姿势','Drink':'喝东西',
 'Fighting spirit':'斗志','Give a present':'送礼物','Hand to mouth':'手捂嘴','Laugh':'大笑',
 'Lean closer':'凑近','Look around':'四处张望','Music':'听音乐','Oh!':'哦！','Peace sign':'剪刀手',
 'Please!':'拜托了！','Pose':'姿势','Ready to go':'准备出发','Showtime':'表演时间',
 'Standing pose':'站姿','Story pose':'剧情姿势','Surprised':'惊讶','Thumbs up':'竖大拇指',
 'Tired':'疲惫','Intimidate':'威吓','Jump in':'跳进来','Character pose':'角色专属姿势',
}
def zh_label(s):
    m = re.match(r'^(.*?)( \d+(?: \d+)?)?$', s)
    base, suffix = m.group(1), m.group(2) or ''
    # Character pose 00 res01 这类带编号后缀的
    m2 = re.match(r'^(Character pose|Story pose) (.+)$', s)
    if m2:
        return f"{BASE[m2.group(1)]} {m2.group(2)}"
    if base not in BASE:
        raise SystemExit(f'动作标签未翻译: {s!r}')
    return BASE[base] + suffix

sorted_ids = sorted(m['id'] for m in src)
out = []
for m in src:
    cid = str(m['character_id'])
    if cid not in names:
        raise SystemExit(f'角色缺中文名: {cid} {m["name"]}')
    e = dict(m)
    e['name_en'] = m['name']
    e['name'] = names[cid]
    e['outfit'] = m.get('outfit_jp') or m['outfit']
    e['display_name'] = f"{names[cid]} — {e['outfit']}"
    e['animation_labels'] = {k: zh_label(v) for k, v in m['animation_labels'].items()}
    e['animation_groups'] = {k: GROUPS[v] for k, v in m['animation_groups'].items()}
    repo = f"chibi-models-{sorted_ids.index(m['id']) // 45 + 1:02d}"
    e['model_url'] = f"https://cdn.jsdelivr.net/gh/xf8410/{repo}@main/{m['id']}.glb"
    if e.get('logo_model_url'):
        e['logo_model_url'] = f"https://cdn.jsdelivr.net/gh/xf8410/{repo}@main/{m['id']}-logo.glb"
    out.append(e)

dest = HERE / 'catalog-zh.json'
dest.write_text(json.dumps({'models': out}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
chars = {e['character_id'] for e in out}
print(f'目录生成：{len(out)} 套服装 / {len(chars)} 个角色，{dest.stat().st_size/1048576:.2f} MB')
print('示例:', out[2]['display_name'], list(out[2]['animation_labels'].values())[:5])
