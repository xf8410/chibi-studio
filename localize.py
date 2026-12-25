#!/usr/bin/env python3
"""Chibi Studio 全汉化：替换 web/ 下全部用户可见英文字符串。
每条替换都断言命中次数，漏改直接报错，不静默跳过。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).parent / 'repo' / 'web'

# (文件, 原文, 中文) —— 原文必须逐字命中
R = [
# ---------- chibi-viewer.html ----------
('chibi-viewer.html','<html lang="en"','<html lang="zh-CN"'),
('chibi-viewer.html','content="Chibi Studio — animated 3D characters, expressions, customizable stages and GIF export in your browser."','content="Q版马娘工作室 — 在浏览器里选赛马娘Q版角色与服装、动作与表情、舞台与灯光，导出透明PNG与循环GIF。"'),
('chibi-viewer.html','<link rel="canonical" href="https://chibi.daftuyda.moe/">','<link rel="canonical" href="https://xf8410.github.io/chibi/">'),
('chibi-viewer.html','content="Chibi Studio">\n  <meta property="og:description"','content="Q版马娘工作室">\n  <meta property="og:description"'),
('chibi-viewer.html','content="Animated 3D Umamusume chibis, expressions, customizable stages and GIF export in your browser."','content="赛马娘Q版3D角色、动作表情、可布置舞台与GIF导出，打开浏览器就能用。"'),
('chibi-viewer.html','<meta property="og:url" content="https://chibi.daftuyda.moe/">','<meta property="og:url" content="https://xf8410.github.io/chibi/">'),
('chibi-viewer.html','content="https://chibi.daftuyda.moe/assets/social/rice-shower-running.gif"','content="https://xf8410.github.io/assets/tokai-teio-running.gif"'),
('chibi-viewer.html','content="Rice Shower running as the camera circles her, on a transparent background."','content="东海帝王在透明背景上奔跑，相机环绕拍摄。"'),
('chibi-viewer.html','<meta name="twitter:title" content="Chibi Studio">','<meta name="twitter:title" content="Q版马娘工作室">'),
('chibi-viewer.html','<title>Chibi Studio</title>','<title>Q版马娘工作室 · xf8410 博客</title>'),
('chibi-viewer.html','aria-label="Pause Rice Shower logo animation" title="Pause logo animation"','aria-label="暂停米浴吉祥物动画" title="暂停吉祥物动画"'),
('chibi-viewer.html','<h1><a href="/chibi">Chibi Studio</a></h1>','<h1><a href="./">Q版马娘工作室</a></h1>'),
('chibi-viewer.html','aria-label="Switch to the JP library" title="Switch to the JP library"','aria-label="切换到日服角色库" title="切换到日服角色库"'),
('chibi-viewer.html','<span id="library-region-label">Global</span>','<span id="library-region-label">国际服</span>'),
('chibi-viewer.html','href="https://github.com/daftuyda/chibi-studio" target="_blank" rel="noopener noreferrer" aria-label="Chibi Studio on GitHub" title="Chibi Studio on GitHub"','href="https://github.com/xf8410/chibi-studio" target="_blank" rel="noopener noreferrer" aria-label="汉化版仓库（上游 daftuyda/chibi-studio）" title="汉化版仓库（上游 daftuyda/chibi-studio）"'),
('chibi-viewer.html','aria-label="Switch to dark mode" title="Switch to dark mode"','aria-label="切换到深色模式" title="切换到深色模式"'),
('chibi-viewer.html','<span id="ui-theme-label">Dark mode</span>','<span id="ui-theme-label">深色模式</span>'),
('chibi-viewer.html','aria-label="3D character preview"','aria-label="3D角色预览"'),
('chibi-viewer.html','<h2 id="stage-name">Your chibi goes here</h2>','<h2 id="stage-name">你的Q版马娘在这里</h2>'),
('chibi-viewer.html','aria-label="3D view. Drag to rotate, right-drag to move, scroll or pinch to zoom. Arrow keys move the camera."','aria-label="3D视图。拖动旋转，右键拖动平移，滚轮或双指缩放，方向键移动相机。"'),
('chibi-viewer.html','aria-label="Move camera"','aria-label="移动相机"'),
('chibi-viewer.html','title="Drag to move the camera instead of rotating" disabled>Move</button>','title="拖动改为平移相机（不旋转）" disabled>移动</button>'),
('chibi-viewer.html','aria-label="Move camera up" title="Move camera up"','aria-label="相机上移" title="相机上移"'),
('chibi-viewer.html','aria-label="Move camera left" title="Move camera left"','aria-label="相机左移" title="相机左移"'),
('chibi-viewer.html','aria-label="Move camera right" title="Move camera right"','aria-label="相机右移" title="相机右移"'),
('chibi-viewer.html','aria-label="Move camera down" title="Move camera down"','aria-label="相机下移" title="相机下移"'),
('chibi-viewer.html','role="status">Getting ready</span>','role="status">准备中</span>'),
('chibi-viewer.html','<h3>Add your first chibi</h3><p>Open a character exported for the browser.<br>Your file opens right in the browser.</p><button id="empty-open" class="primary">Open a GLB file</button><p class="empty-note">Characters in the library appear here automatically.</p>','<h3>添加你的第一个Q版马娘</h3><p>打开一个为浏览器导出的角色文件。<br>文件只在浏览器里打开，不上传。</p><button id="empty-open" class="primary">打开 GLB 文件</button><p class="empty-note">角色库里的角色会自动出现在这里。</p>'),
('chibi-viewer.html','<p id="loading-text">Preparing your character…</p>','<p id="loading-text">正在准备角色…</p>'),
('chibi-viewer.html','<span>Drag to orbit <b>·</b> Right-drag to move <b>·</b> Scroll to zoom</span>','<span>拖动旋转 <b>·</b> 右键拖动平移 <b>·</b> 滚轮缩放</span>'),
('chibi-viewer.html','<summary>Model details</summary><p id="model-details">No character loaded.</p>','<summary>模型详情</summary><p id="model-details">还没有加载角色。</p>'),
('chibi-viewer.html','id="reset-camera" class="quiet" disabled>Reset view</button>','id="reset-camera" class="quiet" disabled>重置视角</button>'),
('chibi-viewer.html','id="save-image" class="quiet" disabled>Save PNG</button>','id="save-image" class="quiet" disabled>保存 PNG</button>'),
('chibi-viewer.html','id="save-gif" class="export-button" disabled>Create GIF ↗</button>','id="save-gif" class="export-button" disabled>制作 GIF ↗</button>'),
('chibi-viewer.html','aria-label="Character controls"','aria-label="角色控制面板"'),
('chibi-viewer.html','<h2>Character</h2><button id="refresh-models" class="icon-button" aria-label="Refresh characters" title="Refresh characters">','<h2>角色</h2><button id="refresh-models" class="icon-button" aria-label="刷新角色列表" title="刷新角色列表">'),
('chibi-viewer.html','placeholder="Find a character…" aria-label="Find a character"','placeholder="搜索角色（中文/日文/英文）…" aria-label="搜索角色"'),
('chibi-viewer.html','<label for="character">Character</label><select id="character" disabled><option>No characters yet</option></select>','<label for="character">角色</label><select id="character" disabled><option>暂无角色</option></select>'),
('chibi-viewer.html','<label for="outfit" class="field-label">Outfit</label><select id="outfit" disabled><option>Choose a character first</option></select>','<label for="outfit" class="field-label">服装</label><select id="outfit" disabled><option>先选一个角色</option></select>'),
('chibi-viewer.html','<p id="library-count" class="help">Checking characters…</p>','<p id="library-count" class="help">正在读取角色库…</p>'),
('chibi-viewer.html','id="open-model" class="secondary">＋ Open a GLB file</button>','id="open-model" class="secondary">＋ 打开 GLB 文件</button>'),
('chibi-viewer.html','<h2>Motion</h2><span id="clip-count" class="count">0 clips</span>','<h2>动作</h2><span id="clip-count" class="count">0 个动作</span>'),
('chibi-viewer.html','<label for="motion-category">Browse motions</label><select id="motion-category" disabled><option value="">All motions</option></select>','<label for="motion-category">动作分类</label><select id="motion-category" disabled><option value="">全部动作</option></select>'),
('chibi-viewer.html','<label for="animation" class="field-label">Animation</label><select id="animation" disabled><option>Load a character first</option></select>','<label for="animation" class="field-label">动作</label><select id="animation" disabled><option>先加载一个角色</option></select>'),
('chibi-viewer.html','aria-label="Pause animation" title="Pause animation"','aria-label="暂停动作" title="暂停动作"'),
('chibi-viewer.html','aria-label="Animation position"','aria-label="动作进度"'),
('chibi-viewer.html','<label for="speed">Playback speed</label>','<label for="speed">播放速度</label>'),
('chibi-viewer.html','<h2>Expression</h2>','<h2>表情</h2>'),
('chibi-viewer.html','<span>Match expression to motion</span>','<span>表情跟随动作</span>'),
('chibi-viewer.html','<span>Natural blinking</span>','<span>自然眨眼</span>'),
('chibi-viewer.html','<p id="face-note" class="help">Face controls become available with a compatible chibi export.</p>','<p id="face-note" class="help">加载带表情数据的Q版模型后，这里可以选表情。</p>'),
('chibi-viewer.html','<h2>Secondary motion</h2>','<h2>次级运动</h2>'),
('chibi-viewer.html','<span>Hair &amp; clothing physics</span>','<span>头发与衣服物理</span>'),
('chibi-viewer.html','<p id="physics-note" class="help">Load a character to check its cloth data.</p>','<p id="physics-note" class="help">加载角色后会检查它的布料物理数据。</p>'),
('chibi-viewer.html','<h2>Your stage</h2><button id="reset-stage" class="quiet reset-stage">Reset</button>','<h2>你的舞台</h2><button id="reset-stage" class="quiet reset-stage">重置</button>'),
('chibi-viewer.html','role="group" aria-label="Stage colour"','role="group" aria-label="舞台配色"'),
('chibi-viewer.html','aria-label="Lilac stage"','aria-label="淡紫舞台"'),
('chibi-viewer.html','aria-label="Peach stage"','aria-label="蜜桃舞台"'),
('chibi-viewer.html','aria-label="Mint stage"','aria-label="薄荷舞台"'),
('chibi-viewer.html','aria-label="Night stage"','aria-label="夜色舞台"'),
('chibi-viewer.html','<label for="background-mode" class="field-label">Background</label><select id="background-mode"><option value="solid">Solid colour</option><option value="gradient">Colour gradient</option><option value="image">My own image</option><option value="transparent">Transparent</option></select>','<label for="background-mode" class="field-label">背景</label><select id="background-mode"><option value="solid">纯色</option><option value="gradient">颜色渐变</option><option value="image">自己的图片</option><option value="transparent">透明</option></select>'),
('chibi-viewer.html','<label>Colour <input id="background-color"','<label>颜色 <input id="background-color"'),
('chibi-viewer.html','>Second colour <input id="background-color-2"','>第二种颜色 <input id="background-color-2"'),
('chibi-viewer.html','<label for="background-image" class="field-label">Background image</label>','<label for="background-image" class="field-label">背景图片</label>'),
('chibi-viewer.html','<span>Show platform</span>','<span>显示平台</span>'),
('chibi-viewer.html','<label>Platform colour <input id="platform-color"','<label>平台颜色 <input id="platform-color"'),
('chibi-viewer.html','>Platform size <output','>平台大小 <output'),
('chibi-viewer.html','<span>Cast shadows</span>','<span>投射阴影</span>'),
('chibi-viewer.html','<span>Show floor grid</span>','<span>显示地面网格</span>'),
('chibi-viewer.html','<span>Slow camera orbit</span>','<span>相机缓慢环绕</span>'),
('chibi-viewer.html','<h2>Lighting</h2>','<h2>灯光</h2>'),
('chibi-viewer.html','<span>Light the character</span>','<span>给角色打光</span>'),
('chibi-viewer.html','<p class="help">Turn on studio lighting to shape the character with light. Off keeps the original texture colours.</p>','<p class="help">打开舞台灯光可以用光影塑造角色；关掉则保留贴图原色。</p>'),
('chibi-viewer.html','>Fill light <output','>补光 <output'),
('chibi-viewer.html','>Main light <output','>主光 <output'),
('chibi-viewer.html','<label>Light colour <input id="light-color"','<label>光的颜色 <input id="light-color"'),
('chibi-viewer.html','>Direction <output','>方向 <output'),
('chibi-viewer.html','>Height <output','>高度 <output'),
('chibi-viewer.html','<span id="repository-link-slot"><!-- Repository link will go here. --></span>','<span id="repository-link-slot">汉化版：克隆自 daftuyda/chibi-studio，界面与动作名全中文；角色版权归 Cygames，同人非商用。 <a href="../">← 回博客主页</a> · <a href="https://github.com/xf8410/chibi-studio">汉化仓库</a> · <a href="https://github.com/daftuyda/chibi-studio">上游仓库</a></span>'),
('chibi-viewer.html','<footer class="page-footer" hidden>','<footer class="page-footer">'),
('chibi-viewer.html','<p class="eyebrow">A LITTLE LOOP TO KEEP</p><h2 id="gif-title">Create a GIF</h2>','<p class="eyebrow">做一个小循环留着</p><h2 id="gif-title">制作 GIF</h2>'),
('chibi-viewer.html','aria-label="Close GIF export"','aria-label="关闭 GIF 导出"'),
('chibi-viewer.html','<label>Shape<select id="gif-shape"><option value="square">Square</option><option value="portrait">Portrait</option><option value="wide">Landscape</option></select></label>','<label>形状<select id="gif-shape"><option value="square">方形</option><option value="portrait">竖版</option><option value="wide">横版</option></select></label>'),
('chibi-viewer.html','<label>Size<select id="gif-size"><option value="256">Small · 256 px</option><option value="512" selected>Medium · 512 px</option><option value="768">Large · 768 px</option></select></label>','<label>尺寸<select id="gif-size"><option value="256">小 · 256 像素</option><option value="512" selected>中 · 512 像素</option><option value="768">大 · 768 像素</option></select></label>'),
('chibi-viewer.html','<label>Frame rate<select id="gif-fps"><option value="10">10 fps · smaller file</option><option value="20" selected>20 fps · balanced</option><option value="25">25 fps · smoother</option></select></label>','<label>帧率<select id="gif-fps"><option value="10">10 fps · 文件更小</option><option value="20" selected>20 fps · 均衡</option><option value="25">25 fps · 更流畅</option></select></label>'),
('chibi-viewer.html','<label>Length<select id="gif-duration"><option value="loop">One animation cycle</option><option value="2">2 seconds</option><option value="4">4 seconds</option><option value="6">6 seconds</option><option value="10">10 seconds</option></select></label>','<label>时长<select id="gif-duration"><option value="loop">一个动作周期</option><option value="2">2 秒</option><option value="4">4 秒</option><option value="6">6 秒</option><option value="10">10 秒</option></select></label>'),
('chibi-viewer.html','<span>Include one full camera turn</span>','<span>包含相机完整转一圈</span>'),
('chibi-viewer.html','<p id="gif-transparency-note" class="help" hidden>GIF transparency has hard edges. Save a PNG for smooth transparent edges.</p>','<p id="gif-transparency-note" class="help" hidden>GIF 的透明是硬边缘；想要平滑的透明边缘请保存 PNG。</p>'),
('chibi-viewer.html','<p id="gif-status" role="status">Uses your current stage.</p>','<p id="gif-status" role="status">使用你当前的舞台设置。</p>'),
('chibi-viewer.html','alt="Preview of your exported animation"','alt="导出动画预览"'),
('chibi-viewer.html','download>Download GIF ↓</a>','download>下载 GIF ↓</a>'),
('chibi-viewer.html','id="gif-cancel" type="button" class="secondary" hidden>Cancel export</button>','id="gif-cancel" type="button" class="secondary" hidden>取消导出</button>'),
('chibi-viewer.html','id="gif-start" type="submit" class="primary">Create GIF</button>','id="gif-start" type="submit" class="primary">制作 GIF</button>'),
('chibi-viewer.html','<p class="help">Created in your browser. Your uploaded files stay private.</p>','<p class="help">在你的浏览器里生成，你打开的文件不会上传。</p>'),
('chibi-viewer.html','<noscript>This viewer needs JavaScript to display a 3D character.</noscript>','<noscript>这个工作室需要 JavaScript 才能显示 3D 角色。</noscript>'),
# ---------- chibi-viewer.js ----------
('chibi-viewer.js',"[['', 'No matching characters']]","[['', '没有匹配的角色']]"),
('chibi-viewer.js',"new Option('Choose a character', '', true, true)","new Option('请选择角色', '', true, true)"),
('chibi-viewer.js',"[['', 'Choose a character first']]","[['', '先选一个角色']]"),
('chibi-viewer.js',"groups[clip.name] || 'Other'","groups[clip.name] || '其他'"),
('chibi-viewer.js',"`Motion ${index + 1}`","`动作 ${index + 1}`"),
('chibi-viewer.js',"new Option('No animation clips in this file', '')","new Option('这个文件里没有动作', '')"),
('chibi-viewer.js',"scene.playing ? 'Pause animation' : 'Play animation'","scene.playing ? '暂停动作' : '播放动作'"),
('chibi-viewer.js',"throw new Error('Please use a GLB smaller than 80 MB.')","throw new Error('请使用小于 80 MB 的 GLB 文件。')"),
('chibi-viewer.js',"throw new Error('This is not a complete GLB file.')","throw new Error('这不是一个完整的 GLB 文件。')"),
('chibi-viewer.js',"throw new Error('Please choose a valid glTF 2 GLB file.')","throw new Error('请选择有效的 glTF 2 GLB 文件。')"),
('chibi-viewer.js',"throw new Error('The GLB metadata is incomplete.')","throw new Error('GLB 元数据不完整。')"),
('chibi-viewer.js',"throw new Error('The GLB metadata could not be read.')","throw new Error('GLB 元数据读不出来。')"),
('chibi-viewer.js',"throw new Error('Please export a self-contained GLB with its textures embedded.')","throw new Error('请导出自带贴图的完整 GLB（贴图内嵌）。')"),
('chibi-viewer.js',"throw new Error('This preview needs an uncompressed GLB. Export without Draco, meshopt or KTX2 compression.')","throw new Error('这里需要未压缩的 GLB。导出时不要用 Draco、meshopt 或 KTX2 压缩。')"),
('chibi-viewer.js',"status('Ready', 'ready')","status('就绪', 'ready')"),
('chibi-viewer.js',"file ? 'Opening your character…' : 'Downloading your character…'","file ? '正在打开你的角色…' : '正在下载角色…'"),
('chibi-viewer.js',"status('Loading')","status('加载中')"),
('chibi-viewer.js',"throw new Error('This character is unavailable. Refresh the character list to try again.')","throw new Error('这个角色暂时加载不了。刷新角色列表再试。')"),
('chibi-viewer.js',"$('#loading-text').textContent = 'Preparing your character…';","$('#loading-text').textContent = '正在准备角色…';"),
('chibi-viewer.js',"[['', 'All motions'], ...categories.map(name => [name, name])]","[['', '全部动作'], ...categories.map(name => [name, name])]"),
('chibi-viewer.js',"`${scene.clips.length} clip${scene.clips.length === 1 ? '' : 's'}`","`${scene.clips.length} 个动作`"),
('chibi-viewer.js',"'Sleeves, hair and clothing follow the motion. Included in GIFs.' : 'Secondary motion becomes available with cloth data in the character export.'","'袖子、头发和衣服会跟着动作动，导出的 GIF 里也包含。' : '这个角色没有布料物理数据，次级运动不可用。'"),
('chibi-viewer.js',"`${stats.meshes} meshes · ${stats.triangles.toLocaleString()} triangles · ${stats.bones} bones · ${stats.animations} animations · ${(buffer.byteLength / 1048576).toFixed(1)} MB. ${file ? 'Opened in your browser; no file uploaded.' : 'Loaded from the character library.'}`","`${stats.meshes} 个网格 · ${stats.triangles.toLocaleString()} 个三角面 · ${stats.bones} 根骨骼 · ${stats.animations} 个动作 · ${(buffer.byteLength / 1048576).toFixed(1)} MB。${file ? '在浏览器里打开，没有上传文件。' : '从角色库加载。'}`"),
('chibi-viewer.js',"error(err.message || 'The character could not be opened. Try another GLB file.')","error(err.message || '这个角色打不开，换个 GLB 文件试试。')"),
('chibi-viewer.js',"status(currentEntry ? 'Previous character kept' : 'Could not load', 'error')","status(currentEntry ? '已保留上一个角色' : '加载失败', 'error')"),
('chibi-viewer.js',"const next = libraryRegion === 'jp' ? 'Global' : 'JP';\n  button.title = `Switch to the ${next} library`;","const next = libraryRegion === 'jp' ? '国际服' : '日服';\n  button.title = `切换到${next}角色库`;"),
('chibi-viewer.js',"$('#library-region-label').textContent = libraryRegion === 'jp' ? 'JP' : 'Global';","$('#library-region-label').textContent = libraryRegion === 'jp' ? '日服' : '国际服';"),
('chibi-viewer.js',"`${libraryRegion === 'jp' ? 'JP' : 'Global'} · ${characters.length} character${characters.length === 1 ? '' : 's'} · ${models.length} outfit${models.length === 1 ? '' : 's'}`","`${libraryRegion === 'jp' ? '日服' : '国际服'} · ${characters.length} 个角色 · ${models.length} 套服装`"),
('chibi-viewer.js',"currentEntry.outfit || 'Outfit from file'","currentEntry.outfit || '文件里的服装'"),
('chibi-viewer.js',"status('Waiting for a character')","status('等待选择角色')"),
('chibi-viewer.js',"fetch('/api/chibi-models')","fetch('api/chibi-models.json')"),
('chibi-viewer.js',"throw new Error('The character list is unavailable. You can still open a GLB file.')","throw new Error('角色列表加载不了，你仍然可以打开本地 GLB 文件。')"),
('chibi-viewer.js',"status('Character list unavailable', 'error')","status('角色列表不可用', 'error')"),
('chibi-viewer.js',"error('Choose a self-contained .glb file to open in the viewer.')","error('请选择自带贴图的 .glb 文件打开。')"),
('chibi-viewer.js',"outfit: 'Opened from a file'","outfit: '从文件打开'"),
('chibi-viewer.js',"status('3D unavailable', 'error')","status('3D 不可用', 'error')"),
('chibi-viewer.js',"error('This browser could not start 3D rendering. Enable hardware acceleration or try a browser with WebGL 2 support.')","error('这个浏览器启动不了 3D 渲染。开启硬件加速，或换一个支持 WebGL 2 的浏览器。')"),
# 搜索同时匹配英文名；表情按钮中文名
('chibi-viewer.js',"searchable(`${character.name} ${character.id} ${character.outfits.map(entry => `${entry.name_jp || ''} ${entry.outfit} ${entry.outfit_jp || ''}`).join(' ')}`)","searchable(`${character.name} ${character.id} ${character.outfits.map(entry => `${entry.name_en || ''} ${entry.name_jp || ''} ${entry.outfit} ${entry.outfit_jp || ''}`).join(' ')}`)"),
('chibi-viewer.js',"button.textContent = name.charAt(0).toUpperCase() + name.slice(1).replaceAll('_', ' ');","button.textContent = ({neutral:'平静',smile:'微笑',happy:'开心',laughing:'大笑',determined:'坚定',angry:'生气',shy:'害羞',sad:'难过',sleepy:'困倦',annoyed:'不耐烦',surprised:'惊讶',excited:'兴奋',shocked:'震惊',dizzy:'晕乎乎',flustered:'慌张',unimpressed:'无语',pouting:'嘟嘴',kiss:'飞吻',drooling:'流口水',smug:'得意',worried:'担心',tired:'疲惫',delighted:'喜悦',puzzled:'困惑'})[name] || name;"),
# ---------- ui-theme.js ----------
('ui-theme.js',"button.setAttribute('aria-label', `Switch to ${next} mode`);\n    button.title = `Switch to ${next} mode`;\n    document.getElementById('ui-theme-label').textContent = dark ? 'Light mode' : 'Dark mode';","button.setAttribute('aria-label', `切换到${dark ? '浅色' : '深色'}模式`);\n    button.title = `切换到${dark ? '浅色' : '深色'}模式`;\n    document.getElementById('ui-theme-label').textContent = dark ? '浅色模式' : '深色模式';"),
# ---------- gif-controls.js ----------
('gif-controls.js',"`${options.width} × ${options.height} · ${options.frames} frames · ${options.seconds.toFixed(2)} seconds`","`${options.width} × ${options.height} · ${options.frames} 帧 · ${options.seconds.toFixed(2)} 秒`"),
('gif-controls.js',"'Uses your current outfit, expression, stage and camera angle.'","'使用你当前的服装、表情、舞台和相机角度。'"),
('gif-controls.js',"'Preparing your GIF…'","'正在准备 GIF…'"),
('gif-controls.js',"`Creating frame ${frame} of ${total}…`","`正在生成第 ${frame} / ${total} 帧…`"),
('gif-controls.js',"`Ready · ${result.width} × ${result.height} · ${(result.blob.size / 1048576).toFixed(2)} MB`","`完成 · ${result.width} × ${result.height} · ${(result.blob.size / 1048576).toFixed(2)} MB`"),
('gif-controls.js',"'Export cancelled. Your stage is ready to use.'","'导出已取消，舞台可以继续用。'"),
# ---------- gif-export.js / gif-worker.js ----------
('gif-export.js',"throw new Error('Choose an animated character first.')","throw new Error('先选一个带动作的角色。')"),
('gif-export.js',"throw new Error('Choose a supported GIF size and frame rate.')","throw new Error('请选择支持的 GIF 尺寸和帧率。')"),
('gif-export.js',"throw new Error('Choose a GIF shape.')","throw new Error('请选择 GIF 形状。')"),
('gif-export.js',"throw new Error('Choose a duration up to 20 seconds. This animation is too long for one complete cycle.')","throw new Error('时长最多 20 秒。这个动作的一个完整周期太长了。')"),
('gif-export.js',"new DOMException('Export cancelled.', 'AbortError')","new DOMException('导出已取消。', 'AbortError')"),
('gif-export.js',"finish(new Error('GIF encoding timed out. Try a smaller image or shorter duration.'))","finish(new Error('GIF 编码超时。试试更小的尺寸或更短的时长。'))"),
('gif-export.js',"finish(new Error('The GIF encoder could not run. Reload the viewer and try again.'))","finish(new Error('GIF 编码器运行不了。刷新页面再试。'))"),
('gif-export.js',"finish(new Error('The browser could not read an encoded frame.'))","finish(new Error('浏览器读不了编码后的帧。'))"),
('gif-worker.js',"throw new Error('Unknown GIF operation.')","throw new Error('未知的 GIF 操作。')"),
# ---------- stage-controls.js ----------
('stage-controls.js',"'Image stays in this browser session.' : 'Choose an image from your computer.'","'图片只留在本次浏览器会话里。' : '从你的设备里选一张图片。'"),
('stage-controls.js',"onError(error.message || 'This image could not be opened.')","onError(error.message || '这张图片打不开。')"),
# ---------- studio-logo.js ----------
('studio-logo.js',"element.setAttribute('aria-label', `${paused ? 'Play' : 'Pause'} Rice Shower logo animation`);\n    element.title = `${paused ? 'Play' : 'Pause'} logo animation`;","element.setAttribute('aria-label', `${paused ? '播放' : '暂停'}米浴吉祥物动画`);\n    element.title = `${paused ? '播放' : '暂停'}吉祥物动画`;"),
('studio-logo.js',"throw new Error('Logo character unavailable')","throw new Error('吉祥物角色不可用')"),
('studio-logo.js',"throw new Error('Logo running animation unavailable')","throw new Error('吉祥物奔跑动作不可用')"),
# ---------- chibi-scene.js ----------
('chibi-scene.js',"throw new Error('Choose a PNG, JPEG or WebP image under 20 MB.')","throw new Error('请选择 20 MB 以内的 PNG、JPEG 或 WebP 图片。')"),
('chibi-scene.js',"throw new Error('Please use a background no larger than 8192 pixels on either side.')","throw new Error('背景图片长宽都不要超过 8192 像素。')"),
('chibi-scene.js',"throw new Error('This file has no visible character geometry.')","throw new Error('这个文件里没有可见的角色模型。')"),
('chibi-scene.js',"throw new Error('Choose an animated character first.')","throw new Error('先选一个带动作的角色。')"),
('chibi-scene.js',"throw new Error('This browser could not prepare the GIF frames.')","throw new Error('这个浏览器准备不了 GIF 帧。')"),
]

def main():
    cache = {}
    missing = []
    for fname, old, new in R:
        if fname not in cache:
            cache[fname] = (ROOT / fname).read_text(encoding='utf-8')
        text = cache[fname]
        n = text.count(old)
        if n == 0:
            missing.append((fname, old[:70]))
            continue
        cache[fname] = text.replace(old, new)
    if missing:
        for f, o in missing:
            print('未命中:', f, repr(o))
        sys.exit(1)
    for fname, text in cache.items():
        (ROOT / fname).write_text(text, encoding='utf-8')
    print(f'汉化完成：{len(R)} 条替换，{len(cache)} 个文件')

if __name__ == '__main__':
    main()
