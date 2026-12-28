# SPDX-License-Identifier: Apache-2.0
import io,tempfile,unittest
from contextlib import redirect_stdout
from pathlib import Path
from PIL import Image
from replay import verify_png,digest,root
class PNG(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.src=root/'paper/figures/central.png'
        self.copy=Path(tmp.name)/'regenerated.png'
        with Image.open(self.src) as im:self.im=im.copy()
    def test_reencoding(self):
        self.im.save(self.copy,compress_level=0)
        self.assertNotEqual(digest(self.copy),digest(self.src))
        msg=io.StringIO()
        with redirect_stdout(msg):verify_png(self.copy,self.src)
        self.assertIn('encoded bytes differ',msg.getvalue())
    def test_single_bit_in_one_pixel(self):
        r,g,b=self.im.getpixel((0,0))
        self.im.putpixel((0,0),(r^1,g,b))
        self.im.save(self.copy)
        with self.assertRaisesRegex(ValueError,'pixel mismatch'):verify_png(self.copy,self.src)
    def test_shape_mode_format_and_animation(self):
        for v in [self.im.convert('RGBA'),self.im.crop((0,0,10,10))]:
            v.save(self.copy)
            self.assertRaises(ValueError,verify_png,self.copy,self.src)
        self.im.save(self.copy,format='BMP')
        self.assertRaises(ValueError,verify_png,self.copy,self.src)
        self.im.save(self.copy,save_all=True,append_images=[Image.new('RGB',self.im.size)])
        self.assertRaises(ValueError,verify_png,self.copy,self.src)
if __name__=='__main__':unittest.main()
