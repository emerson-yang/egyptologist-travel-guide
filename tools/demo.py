"""Generate an original geometric fixture and a self-contained demo."""
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'egyptologist-travel-guide'


def make(folder):
    folder.mkdir(parents=True, exist_ok=True)
    image = Image.new('RGB', (960, 480), '#eee0c5')
    draw = ImageDraw.Draw(image)
    draw.ellipse((110, 100, 390, 380), fill='#bd6737')
    draw.polygon([(710, 100), (860, 380), (560, 380)], fill='#156566')
    image.save(folder / 'sample.png')
    data = dict(title='交互图解演示', summary='选择彩色图形，查看对应区域。', limits='这是合成图形，不含真实铭文。',
                version='Demo 1', date='—', regions=[
                    dict(id='A', box=[90, 80, 410, 400], title='左侧圆形', status='演示', text='橙色圆形。'),
                    dict(id='B', box=[540, 80, 880, 400], title='右侧三角形', status='演示', text='绿色三角形。')])
    (folder / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    return data


if __name__ == '__main__':
    folder = ROOT / 'dist' / 'demo'
    make(folder)
    subprocess.run([sys.executable, str(SKILL / 'scripts/render_photo_report.py'),
                    str(folder / 'data.json'), str(folder / 'sample.png'),
                    str(folder / 'report.html'), *sys.argv[1:]], check=True)
