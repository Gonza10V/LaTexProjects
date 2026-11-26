"""Extract Figure 4 panel groups as vector PDFs, without altering plotted data.

Source: Chemla et al., doi:10.1038/s41587-025-02622-y, PDF page 7.
Crop coordinates are PDF points measured from the top-left of the source page.
The original PDF remains at its user-supplied location; it is not redistributed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[2]
CROPS = {
    'ebugs-fig4-af.pdf': (39, 52, 528, 201),
    'ebugs-fig4-ag.pdf': (39, 52, 528, 311),
    'ebugs-fig4-ad.pdf': (39, 52, 528, 101),
    'ebugs-fig4-ef.pdf': (39, 153, 528, 100),
    'ebugs-fig4-g.pdf': (39, 255, 132, 108),
    'ebugs-fig4-h.pdf': (39, 363, 528, 202),
    'ebugs-fig4-ij.pdf': (171, 254, 195, 109),
}
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--only', choices=CROPS)
    args = parser.parse_args()
    source = args.pdf.resolve()
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    records = []
    for name, (x, top, width, height) in CROPS.items():
        if args.only and name != args.only:
            continue
        target = ROOT / 'figures/generated' / name
        bottom = 790.866 - top - height
        subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE',
            '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.5', '-dPreserveAnnots=false', '-dNO_PDFMARK_OUTLINES', '-dNO_PDFMARK_DESTS', '-dAutoRotatePages=/None', '-dFIXEDMEDIA',
            f'-dDEVICEWIDTHPOINTS={width}', f'-dDEVICEHEIGHTPOINTS={height}',
            '-dFirstPage=7', '-dLastPage=7', f'-sOutputFile={target}',
            '-c', f'<</PageOffset [{-x} {-bottom}]>> setpagedevice',
            '-f', str(source)], check=True)
        records.append({'file': name, 'source': str(source), 'source_sha256': digest,
            'doi': '10.1038/s41587-025-02622-y', 'pdf_page': 7,
            'crop_top_left_pdf_points': [x, top, width, height],
            'page_height_points': 790.866,
            'modification': ('vector bounding crop; native TeX L-shaped clipping in ebugs-fig4-ag.tex omits i/j' if name == 'ebugs-fig4-ag.pdf' else 'vector-preserving panel crop; no data or labels altered'),
            'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
    manifest = ROOT / 'sources/images/ebugs-figure4.json'
    previous = {r['file']: r for r in json.loads(manifest.read_text())} if manifest.exists() else {}
    previous.update({r['file']: r for r in records})
    manifest.write_text(json.dumps(list(previous.values()), indent=2)+'\n')
if __name__ == '__main__':
    main()
