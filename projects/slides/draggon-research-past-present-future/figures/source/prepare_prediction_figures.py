"""Prepare the two prediction figures. Use the existing workshop Python wrapper.
The scaling-law PDF must already have been downloaded from its recorded arXiv URL.
"""
import argparse, subprocess
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scaling_pdf',type=Path)
    args=parser.parse_args()
    Image.open(ROOT/'sources/images/seqtrainer-workflow.webp').convert('RGB').save(ROOT/'figures/generated/seqtrainer-workflow.png')
    target=ROOT/'figures/generated/kaplan2020-figure1.pdf'
    # PDF page 3, crop in points from top left; page height 792 pt.
    x,top,width,height=88,68,440,136
    subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.5','-dPreserveAnnots=false','-dNO_PDFMARK_OUTLINES','-dNO_PDFMARK_DESTS','-dAutoRotatePages=/None','-dFIXEDMEDIA',f'-dDEVICEWIDTHPOINTS={width}',f'-dDEVICEHEIGHTPOINTS={height}','-dFirstPage=3','-dLastPage=3',f'-sOutputFile={target}','-c',f'<</PageOffset [{-x} {-(792-top-height)}]>> setpagedevice','-f',str(args.scaling_pdf.resolve())],check=True)
if __name__=='__main__':main()
