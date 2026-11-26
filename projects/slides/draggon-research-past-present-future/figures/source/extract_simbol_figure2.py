"""Extract the complete SimBOL YES-gate Figure 2 as a vector PDF.

The supplied manuscript puts Figure 2 on PDF page 14. Crop coordinates are
PDF points from the top-left; all four panels are retained, caption excluded.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[2]
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    args = parser.parse_args()
    source = args.pdf.resolve()
    x, top, width, height = 56, 69, 484, 389
    page_height = 841.89
    target = ROOT / 'figures/generated/simbol-figure2.pdf'
    subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE',
        '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.5', '-dPreserveAnnots=false',
        '-dNO_PDFMARK_OUTLINES', '-dNO_PDFMARK_DESTS', '-dAutoRotatePages=/None',
        '-dFIXEDMEDIA', f'-dDEVICEWIDTHPOINTS={width}', f'-dDEVICEHEIGHTPOINTS={height}',
        '-dFirstPage=14', '-dLastPage=14', f'-sOutputFile={target}',
        '-c', f'<</PageOffset [{-x} {-(page_height-top-height)}]>> setpagedevice',
        '-f', str(source)], check=True)
    record={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'pdf_page':14,'figure':2,'crop_top_left_pdf_points':[x,top,width,height],
        'page_height_points':page_height,'modification':'vector crop; four panels retained, caption omitted; annotations/bookmarks discarded',
        'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
    (ROOT/'sources/images/simbol-figure2.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':
    main()
