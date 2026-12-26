# SPDX-License-Identifier: MIT
"""Add a clearly marked explanatory legend to actual Blender renders."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
M=Path(__file__).resolve().parents[1]/'media'
def font(size,bold=False):
 p=Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
 return ImageFont.truetype(str(p),size)
for n in ('assembly','exploded'):
 raw=Image.open(M/(n+'.png')).convert('RGB')
 c=Image.new('RGB',(1400,1080),(12,20,31));d=ImageDraw.Draw(c)
 d.text((44,26),'BRICKDRIVE  /  MECHANICAL STUDY',font=font(19,True),fill=(83,220,220))
 d.text((44,57),('Packaging concept' if n=='assembly' else 'Exploded component envelopes'),font=font(38,True),fill=(237,243,250))
 d.text((44,105),'42204-size reference envelope • original CAD • not measured or fit-tested',font=font(20),fill=(160,178,194))
 c.paste(raw.resize((1200,789),Image.Resampling.LANCZOS),(100,146))
 legend=[((180,48,32),'Single Buggy motor'),((66,108,211),'EMAX digital servo'),((35,132,205),'2S 1000mAh pack'),((30,150,99),'ESP32-S3 camera + power'),((40,206,205),'Removable fit coupons'),((211,158,53),'Illustrative drive axes')]
 for i,(color,name) in enumerate(legend):
  x=50+(i%3)*460;y=954+(i//3)*37;d.rounded_rectangle((x,y,x+18,y+18),radius=4,fill=color);d.text((x+30,y-3),name,font=font(19),fill=(221,231,242))
 d.text((50,1040),'No OEM geometry or third-party instructions included. Exact support & drivetrain alignment require actual measurements.',font=font(17),fill=(145,164,182))
 c.save(M/(n+'-preview.webp'),quality=91,method=6)
