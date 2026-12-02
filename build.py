# 把討論站的 index.html 包成完整網頁（補上 charset、手機縮放設定），輸出到這個資料夾給 GitHub Pages 用。
# 用法：python -I build.py
import io, os
here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, '..', '討論站', 'index.html'), encoding='utf-8').read()
head = ('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="robots" content="noindex, nofollow"></head><body>')
io.open(os.path.join(here, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + src + '</body></html>\n')
print('ok')
