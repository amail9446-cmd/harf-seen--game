#!/usr/bin/env python3
"""Embed fonts into the template -> index.html (single self-contained file)."""
import base64, pathlib
root = pathlib.Path(__file__).parent
F = [("AmiriX",400,"amiri-arabic-400-normal"),("AmiriX",700,"amiri-arabic-700-normal"),
     ("RuqaaX",700,"aref-ruqaa-arabic-700-normal"),("KufiX",700,"reem-kufi-arabic-700-normal"),
     ("QahiriX",400,"qahiri-arabic-400-normal"),("GulzarX",400,"gulzar-arabic-400-normal"),
     ("Messiri",500,"el-messiri-arabic-500-normal"),("Messiri",700,"el-messiri-arabic-700-normal")]
css = ""
for fam, w, fn in F:
    b = base64.b64encode((root/"src/fonts"/(fn+".woff2")).read_bytes()).decode()
    css += f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b}) format('woff2')}}\n"
html = (root/"src/index.template.html").read_text(encoding="utf-8").replace("/*FONTFACES*/", css)
(root/"index.html").write_text(html, encoding="utf-8")
print("index.html", len(html)//1024, "KB")
