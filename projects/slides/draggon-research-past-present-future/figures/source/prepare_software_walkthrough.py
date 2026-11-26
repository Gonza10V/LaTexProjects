"""Copy presenter screenshots unchanged and extract complete manuscript figures.
Run with the existing workshop Python wrapper. Uses standard library and Ghostscript.
The internal manuscript stays external; its checksum and figure crops are recorded.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[2]
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf',type=Path)
    args=parser.parse_args()
    records=[]
    for row in json.loads((ROOT/'sources/images/software-screenshots-inputs.json').read_text()):
        source=Path(row['source'])
        target=ROOT/'figures/generated'/row['file']
        shutil.copyfile(source,target)
        records.append(dict(row,source_sha256=digest(source),sha256=digest(target),modification='copied unchanged',origin='Presenter-supplied screenshot',received='2026-11-11'))
    source=args.pdf.resolve()
    for figure,page,crop in [(1,4,(74,68,466,205)),(2,6,(72,70,468,318))]:
        x,top,width,height=crop
        target=ROOT/f'figures/generated/cellmodeller2-figure{figure}.pdf'
        subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.5','-dPreserveAnnots=false','-dNO_PDFMARK_OUTLINES','-dNO_PDFMARK_DESTS','-dAutoRotatePages=/None','-dFIXEDMEDIA',f'-dDEVICEWIDTHPOINTS={width}',f'-dDEVICEHEIGHTPOINTS={height}',f'-dFirstPage={page}',f'-dLastPage={page}',f'-sOutputFile={target}','-c',f'<</PageOffset [{-x} {-(792-top-height)}]>> setpagedevice','-f',str(source)],check=True)
        records.append(dict(file=target.name,source=str(source),source_sha256=digest(source),sha256=digest(target),figure=figure,pdf_page=page,page_height_points=792,crop_top_left_pdf_points=list(crop),modification='Vector crop; all panels, labels and legends retained; manuscript caption and surrounding text omitted',origin='Presenter-supplied internal manuscript',received='2026-11-11'))
    (ROOT/'sources/images/software-walkthrough-provenance.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__': main()
