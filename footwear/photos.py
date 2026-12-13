"""Run privately with originals/ and manually reviewed white-on-black outsole masks in masks/."""
from PIL import Image,ImageOps,ImageEnhance
from pathlib import Path
import csv
Path('processed').mkdir(exist_ok=True)
for r in csv.DictReader(open('measurements.csv')):
 if not r['original']:continue
 def prep(folder,key):
  return ImageOps.exif_transpose(Image.open(Path(folder,r[key]))).rotate(float(r['rotation']),expand=True,resample=Image.Resampling.BICUBIC)
 a=prep('originals','original').convert('RGB')
 m=prep('masks','mask').convert('L')
 a=ImageEnhance.Brightness(a).enhance(float(r['exposure']))
 b=Image.composite(a,Image.new('RGB',a.size,'white'),m).crop(m.getbbox())
 b=ImageOps.pad(b,(600,1500),color='white')
 b.info.clear()
 b.save('processed/'+r['id']+r['side']+'.webp',lossless=True)
