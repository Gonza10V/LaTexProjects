"""Execute a temporary P2 notebook copy and verify source/figure parity."""
from __future__ import annotations
import base64, hashlib, json, re, shutil, tempfile, time
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path
import nbformat
from nbclient import NotebookClient
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'notebooks/instructor/p2-genetic-switches-oscillators-transfer.ipynb'
EXECUTED=ROOT/'notebooks/executed/p2-genetic-switches-oscillators-transfer.executed.ipynb'
EVIDENCE=ROOT/'validation/p2-validation-evidence.json'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    before=sha(SOURCE);start=time.perf_counter()
    with tempfile.TemporaryDirectory(prefix='p2-execute-') as td:
        copy=Path(td)/SOURCE.name;shutil.copy2(SOURCE,copy)
        notebook=nbformat.read(copy,as_version=4)
        NotebookClient(notebook,timeout=300,kernel_name='python3',shutdown_kernel='immediate',
                       resources={'metadata':{'path':str(ROOT)}}).execute()
        EXECUTED.parent.mkdir(parents=True,exist_ok=True);nbformat.write(notebook,EXECUTED)
    assert sha(SOURCE)==before, 'source notebook changed'
    ids=[cell.id for cell in notebook.cells]
    assert len(ids)==len(set(ids)) and all(i.startswith('p2-') for i in ids)
    assert notebook.metadata.semtm0009.practical=='P2'
    markdown='\n'.join(c.source for c in notebook.cells if c.cell_type=='markdown')
    assert '\\[' in markdown and '$$' not in markdown
    assert 'Advanced / optional' in markdown
    figures=[]
    for cell in notebook.cells:
        if cell.cell_type!='code':continue
        stems=re.findall(r'render_figure\(fig,\s*["\']([^"\']+)["\']\)',cell.source)
        if cell.id=='p2-toggle-phase':
            stems=['p2-toggle-grid','p2-toggle-arrows','p2-toggle-nullclines',
                   'p2-toggle-roots','p2-toggle-trajectories']
        images=[out.data['image/png'] for out in cell.outputs if out.output_type in ('display_data','execute_result') and 'image/png' in out.data]
        if stems:assert len(stems)==len(images),(cell.id,stems,len(images))
        for stem,encoded in zip(stems,images):
            png=ROOT/'figures/generated'/f'{stem}.png';pdf=ROOT/'figures/generated'/f'{stem}.pdf'
            assert png.exists() and pdf.exists(),stem
            data=base64.b64decode(encoded)
            assert data==png.read_bytes(),f'inline mismatch {stem}'
            picture=Image.open(BytesIO(data));assert picture.width>=500 and picture.height>=300
            figures.append({'stem':stem,'cell':cell.id,'png_sha256':sha(png),
                            'pdf_sha256':sha(pdf),'size':list(picture.size)})
    assert len(figures)==23,len(figures)
    evidence={'timestamp_utc':datetime.now(timezone.utc).isoformat(),
        'python':'3.12 locked project environment','source_sha256':before,
        'executed_sha256':sha(EXECUTED),'elapsed_seconds':time.perf_counter()-start,
        'cell_count':len(ids),'figure_count':len(figures),'figures':figures,
        'fresh_remote_colab':'not_run','source_unchanged':True,'inline_png_parity':True}
    EVIDENCE.parent.mkdir(exist_ok=True);EVIDENCE.write_text(json.dumps(evidence,indent=2)+'\n')
    print('P2 clean-kernel pass:',len(ids),'cells,',len(figures),'figures in',round(evidence['elapsed_seconds'],1),'s')
if __name__=='__main__':main()
