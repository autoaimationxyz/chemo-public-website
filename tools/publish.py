"""Create an allowlisted Pages artifact; no tooling or internal Markdown is published."""
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'_site'
DEST.mkdir(exist_ok=True)
for name in ['index.html','about.html','solutions.html','products.html','projects.html','company-profile.html','certifications.html','contact.html','quote.html','404.html','robots.txt','sitemap.xml','favicon.png','apple-touch-icon.png','.nojekyll']:
    shutil.copy2(ROOT/name,DEST/name)
shutil.copytree(ROOT/'assets',DEST/'assets',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.md','*.json','*.py','*.txt'))
assert not (DEST/'tools').exists()
assert not list(DEST.rglob('*.md'))
print('Allowlisted site artifact ready in _site.')
