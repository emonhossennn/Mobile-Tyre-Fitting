# Generates navigable static design preview with shared Django templates via Jinja2.
from pathlib import Path
import sys,json,shutil
from jinja2 import Environment,FileSystemLoader,select_autoescape
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from siteapp.content import BUSINESS,service_dicts,area_dicts,REVIEWS,FAQS
from siteapp.gallery import load_jobs
jobs=load_jobs(strict=True)
out=ROOT/'preview'/'site';out.mkdir(parents=True,exist_ok=True)
shutil.copytree(ROOT/'static',out/'static',dirs_exist_ok=True)
env=Environment(loader=FileSystemLoader(ROOT/'templates'),autoescape=select_autoescape(['html']))
base=dict(business=BUSINESS,title='Tee4Tyre | Design preview',description='Mobile tyre assistance across London.',canonical='https://tee4tyre.com/',indexable=False,schema_json='{}',react_enabled=False,gallery_available=bool(jobs),show_gallery_empty=True)
services=service_dicts();areas=area_dicts()
def render(path,template,**kw):
    p=out/path.strip('/')/'index.html';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(env.get_template(template).render(**{**base,**kw}),encoding='utf-8')
render('/','home.html',services=services,areas=areas,reviews=[dict(name=n,quote=q) for n,q in REVIEWS],faqs=FAQS,jobs=jobs[:6])
render("gallery","gallery.html",jobs=jobs)
for path,title,entries in [('services','Mobile tyre & roadside services',services),('blog','Tyre advice',[])]:render(path,'listing.html',heading=title,entries=entries)
render('areas','areas.html',areas=areas)
for entries in [services,areas]:
    for item in entries:render(item['url'],'detail.html',heading=item['title'],intro=item['summary'],paragraphs=item['body'].split('\n\n'),related=[x for x in entries if x!=item])
render('contact','contact.html');render('about','detail.html',heading='We come to you.',intro='Mobile tyre and roadside assistance across London.',paragraphs=['Contact Tee4Tyre to arrange assistance.'],related=services);render('privacy','detail.html',heading='Privacy information',intro='Draft — to be reviewed before launch.',paragraphs=['Contact the business for information about personal data.'],related=[])
# Make all internal links relative so the preview also works from an extracted folder.
import re,os
for f in out.rglob('*.html'):
    def relative(m):
        path=m.group(2); dest=out/path.lstrip('/'); dest=dest/'index.html' if path.endswith('/') else dest
        return m.group(1)+'="'+os.path.relpath(dest,f.parent).replace(os.sep,'/')+'"'
    html=f.read_text().replace('href="/#reviews"','href="'+os.path.relpath(out/'index.html',f.parent).replace(os.sep,'/')+'#reviews"')
    f.write_text(re.sub(r'(href|src)="(/[^"#]*)"',relative,html),encoding='utf-8')
