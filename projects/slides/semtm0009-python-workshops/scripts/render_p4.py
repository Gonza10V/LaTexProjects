"""Rasterize the compiled P4 deck and representative P1/P2 pages for review."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
SLUG='p4-coursework-skills-clinic'

def render(pdf,destination):
    destination.mkdir(parents=True,exist_ok=True)
    gs=shutil.which('gs')
    if not gs:
        raise SystemExit('Ghostscript is unavailable; do not install without approval')
    subprocess.run([gs,'-q','-dNOPAUSE','-dBATCH','-sDEVICE=png16m','-r135',
        f'-sOutputFile={destination}/page-%02d.png',str(pdf)],check=True)
    pages=sorted(destination.glob('page-*.png'))
    for start in range(0,len(pages),6):
        sheet=Image.new('RGB',(1920,1170),'#dddddd'); draw=ImageDraw.Draw(sheet)
        for j,path in enumerate(pages[start:start+6]):
            im=Image.open(path).convert('RGB'); im.thumbnail((960,540))
            x=(j%2)*960; y=(j//2)*390
            # 2 columns, 3 rows; retain native 16:9 aspect at 640x360.
            im.thumbnail((640,360)); x+=160
            sheet.paste(im,(x,y)); draw.text((x,y+362),path.stem,fill='black')
        sheet.save(destination/f'contact-{start//6+1:02d}.png')
    return pages


def main():
    pdf=ROOT/'build'/SLUG/(SLUG+'.pdf')
    pages=render(pdf,ROOT/'build'/SLUG/'review')
    references={}
    for slug in ['p1-reduced-neuron-foundation','p2-genetic-switches-oscillators-transfer']:
        ref=ROOT/'build'/slug/(slug+'.pdf')
        dest=ROOT/'build'/SLUG/'review'/slug; dest.mkdir(exist_ok=True)
        subprocess.run([shutil.which('gs'),'-q','-dNOPAUSE','-dBATCH','-dFirstPage=4',
            '-dLastPage=9','-sDEVICE=png16m','-r110',f'-sOutputFile={dest}/page-%02d.png',str(ref)],check=True)
        references[slug]=6
    report={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(pages),
            'comparison_pages_rasterized':references,'visual_inspection':'pending'}
    (ROOT/'build'/SLUG/'rasterization.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
