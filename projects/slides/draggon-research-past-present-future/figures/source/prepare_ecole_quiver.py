"""Prepare presenter-selected Ecole research panels and a GFlowNet GIF frame.
Run through the existing workshop Python wrapper. Retains scientific pixels.
"""
from pathlib import Path
from PIL import Image
import hashlib, json, shutil
ROOT=Path(__file__).resolve().parents[2]
STAGE=ROOT.parent/'titans-seqtrainer-stage-c'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    records=[]
    for name,target_name in [('figure_1_model_architecture.png','ecole-memory-architecture.png'),('figure_4_biological_calibration.png','ecole-generation-calibration.png')]:
        source=STAGE/'figures/generated'/name;target=ROOT/'figures/generated'/target_name
        shutil.copyfile(source,target)
        records.append(dict(source=str(source),file=target.name,source_sha256=digest(source),sha256=digest(target),modification='Copied unchanged',origin='Presenter-selected historical Stage C / C16 package figure'))
    source=STAGE/'figures/generated/c19_learning_dynamics.png';target=ROOT/'figures/generated/ecole-training-bpb.png'
    crop=(0,70,1390,945)
    Image.open(source).crop(crop).save(target)
    records.append(dict(source=str(source),file=target.name,source_sha256=digest(source),sha256=digest(target),crop_pixels=list(crop),modification='Top-left panel only, original axes/legend retained; global title and other panels excluded',origin='Historical C19 cumulative review, 2026-08-08'))
    source=Path('/Users/gonzalovidal/Downloads/gflownet_anim-1.gif');archive=ROOT/'sources/images/gflownet_anim-1.gif';shutil.copyfile(source,archive)
    target=ROOT/'figures/generated/gflownet-flow-frame.png';im=Image.open(source);im.seek(167);im.convert('RGB').save(target)
    records.append(dict(source=str(source),file=target.name,source_sha256=digest(source),sha256=digest(target),archived_original=str(archive.relative_to(ROOT)),frame_index=167,frame_count=im.n_frames,modification='Representative GIF frame converted to static RGB PNG for PDF',origin='Presenter-supplied GFlowNet animation; matching state-flow illustration credited to Yoshua Bengio (2022)',source_page='https://yoshuabengio.org/en/blog/generative-flow-networks',license='Presenter-requested reproduction; no additional license asserted'))
    (ROOT/'sources/images/ecole-quiver-provenance.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':main()
