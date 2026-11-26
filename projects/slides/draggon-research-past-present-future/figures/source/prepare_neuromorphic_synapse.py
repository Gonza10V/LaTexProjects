"""Prepare presenter artwork and vector Figure 0.1 from the supplied KAN paper.
Use the existing workshop Python wrapper; no figure data or labels are changed.
"""
from pathlib import Path
from PIL import Image
import hashlib,json,shutil,subprocess,zipfile,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[2]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    records=[]
    source=Path('/Users/gonzalovidal/Downloads/featured_hu_5e91e997097f6677.webp')
    archived=ROOT/'sources/images/neuromorphic-genetic-networks.webp';shutil.copyfile(source,archived)
    target=ROOT/'figures/generated/neuromorphic-genetic-networks.png';Image.open(source).convert('RGB').save(target)
    records.append(dict(source=str(source),source_sha256=digest(source),file=str(target.relative_to(ROOT)),sha256=digest(target),modification='Lossless RGB PNG conversion; entire presenter-supplied illustration retained',original_authorship='Not specified by presenter',license='Presenter-requested reproduction; no additional license asserted'))
    source=Path('/Users/gonzalovidal/Gonzalo/Synthetic Biology/Bibliography/KAN: Kolmogorov–Arnold Networks.pdf')
    target=ROOT/'figures/generated/kan-figure01.pdf';x,top,width,height=140,476,326,204
    subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.5','-dPreserveAnnots=false','-dNO_PDFMARK_OUTLINES','-dNO_PDFMARK_DESTS','-dAutoRotatePages=/None','-dFIXEDMEDIA',f'-dDEVICEWIDTHPOINTS={width}',f'-dDEVICEHEIGHTPOINTS={height}','-dFirstPage=1','-dLastPage=1',f'-sOutputFile={target}','-c',f'<</PageOffset [{-x} {-(792-top-height)}]>> setpagedevice','-f',str(source)],check=True)
    records.append(dict(source=str(source),source_sha256=digest(source),file=str(target.relative_to(ROOT)),sha256=digest(target),pdf_page=1,figure='0.1',crop_top_left_pdf_points=[x,top,width,height],page_height_points=792,modification='Vector crop; complete comparison table including panels a–d and equations; caption excluded',citation='Liu et al. (2025), arXiv:2404.19756v5, accepted ICLR 2025'))
    source=Path('/Users/gonzalovidal/Downloads/BBSRC NIA one pager GV.docx')
    with zipfile.ZipFile(source) as z:
        root=ET.fromstring(z.read('word/document.xml'))
        paragraphs=[''.join(t.text or '' for t in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t')) for p in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p')]
    excerpt='\n\n'.join(p for p in paragraphs if p and not p.startswith('[1]'))
    # Full proposal stays external. Record only task-relevant claims and its hash.
    record=dict(source=str(source),source_sha256=digest(source),title='SYNAPSE: Engineering synthetic computing organelles in bacteria',acronym='Synthetic Neural Architectures through Programmable Spatial Engineering',status='Five-year research concept, not funded-award or demonstrated-result evidence',claims=['Compare equivalent networks free in cytoplasm, on scaffolds and in synthetic membraneless organelles','Balance molecular enrichment, mobility and exchange','Measure fidelity, responsiveness, robustness and cellular burden'],received='2026-11-11')
    (ROOT/'sources/documents/synapse-source.json').write_text(json.dumps(record,indent=2)+'\n')
    (ROOT/'sources/images/neuromorphic-synapse-provenance.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':main()
