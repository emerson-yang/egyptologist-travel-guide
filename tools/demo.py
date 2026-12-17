"""Generate an original geometric fixture and a self-contained demo."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'egyptologist-travel-guide'


SAMPLES = {
    'en': ('English', 'Interactive guide', 'Select a shape to inspect it.', 'Synthetic image without inscriptions.', 'Circle on the left', 'Orange circle.', 'Triangle on the right', 'Green triangle.', 'Example'),
    'fr': ('Français', 'Guide interactif', 'Sélectionnez une forme pour la voir en détail.', 'Image de démonstration sans inscription.', 'Cercle à gauche', 'Cercle orange.', 'Triangle à droite', 'Triangle vert.', 'Exemple'),
    'es': ('Español', 'Guía interactiva', 'Selecciona una figura para verla en detalle.', 'Imagen de ejemplo sin inscripciones.', 'Círculo a la izquierda', 'Círculo naranja.', 'Triángulo a la derecha', 'Triángulo verde.', 'Ejemplo'),
    'pt': ('Português', 'Guia interativo', 'Selecione uma forma para ver os detalhes.', 'Imagem de exemplo sem inscrições.', 'Círculo à esquerda', 'Círculo laranja.', 'Triângulo à direita', 'Triângulo verde.', 'Exemplo'),
    'ar': ('العربية', 'دليل تفاعلي', 'اختر شكلاً لعرض تفاصيله.', 'صورة توضيحية بلا نقوش.', 'دائرة على اليسار', 'دائرة برتقالية.', 'مثلث على اليمين', 'مثلث أخضر.', 'مثال'),
    'zh-Hans': ('简体中文', '交互图解演示', '选择图形查看细节。', '这是合成图形，不含真实铭文。', '左侧圆形', '橙色圆形。', '右侧三角形', '绿色三角形。', '演示'),
    'zh-Hant': ('繁體中文', '互動圖解示例', '選擇圖形查看細節。', '這是合成圖形，不含真實銘文。', '左側圓形', '橙色圓形。', '右側三角形', '綠色三角形。', '示例'),
}


def make(folder, lang='en'):
    folder.mkdir(parents=True, exist_ok=True)
    image = Image.new('RGB', (960, 480), '#eee0c5')
    draw = ImageDraw.Draw(image)
    draw.ellipse((110, 100, 390, 380), fill='#bd6737')
    draw.polygon([(710, 100), (860, 380), (560, 380)], fill='#156566')
    image.save(folder / 'sample.png')
    _, title, summary, limits, left, circle, right, triangle, status = SAMPLES[lang]
    data = dict(lang=lang, title=title, summary=summary, limits=limits,
                version='1', date='—', regions=[
                    dict(id='A', box=[90, 80, 410, 400], title=left, status=status, text=circle),
                    dict(id='B', box=[540, 80, 880, 400], title=right, status=status, text=triangle)])
    (folder / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--lang', choices=SAMPLES, default='en')
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = ROOT / 'dist' / 'demo'
    for lang in SAMPLES if args.all else [args.lang]:
        folder = root / lang if args.all else root
        make(folder, lang)
        subprocess.run([sys.executable, str(SKILL / 'scripts/render_photo_report.py'),
                        str(folder / 'data.json'), str(folder / 'sample.png'),
                        str(folder / 'report.html'), *(['--check'] if args.check else [])], check=True)
    if args.all:
        options = [value for code in SAMPLES if code != 'en'
                   for value in ('--alternate', str(root / code / 'data.json'))]
        subprocess.run([sys.executable, str(SKILL / 'scripts/render_photo_report.py'),
                        str(root / 'en/data.json'), str(root / 'en/sample.png'),
                        str(root / 'multilingual.html'), *options,
                        *(['--check'] if args.check else [])], check=True)
        links = ''.join(f'<a lang="{k}" dir="auto" href="{k}/report.html">{v[0]}</a>'
                        for k, v in SAMPLES.items())
        (root / 'index.html').write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Egyptologist Travel Guide</title><style>body{max-width:40rem;margin:10vh auto;'
            'background:#f5f1e7;color:#174749;font:18px system-ui;padding:1rem}'
            'a{display:block;border-bottom:1px solid #dbd1bb;padding:1rem;color:inherit}'
            'a:hover,a:focus{background:white}</style><h1>Egyptologist Travel Guide</h1>'
            '<p>Choose a sample report · 选择示例语言</p>' + '<a href="multilingual.html">All languages · 多语言切换与朗读</a>' + links + '</html>', encoding='utf-8')
