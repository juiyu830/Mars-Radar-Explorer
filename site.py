import json,html

def build_site(root,data,count):
    template=(root/'website/template.html').read_text(encoding='utf-8')
    # Inline data avoids fetch/file:// restrictions.
    out=template.replace('__CATALOG__',json.dumps(data,separators=(',',':')).replace('</','<\\/')).replace('__COUNT__',str(count)).replace('__CASES__',html.escape((root/'website/cases.html').read_text(encoding='utf-8'),quote=True))
    (root/'website/index.html').write_text(out,encoding='utf-8')
