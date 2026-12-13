"""Run after build.py. Keep the original feature intact."""
from pathlib import Path
s=Path('../beyond-500.html').read_text()
a,b=s.index('<p>I often train'),s.index('<p>Footwear can')
old=s[a:b]
s=s[:a]+Path('review.fragment').read_text().replace('HEART',old)+s[b:]
s=s.replace('<title>Beyond','<title>Performance review · Beyond').replace('</style>',Path('review.css').read_text()+'</style>').replace('</script>','const years='+Path('years.json').read_text()+';\n'+Path('review.js').read_text()+'</script>')
s=s.replace('<h1>Beyond','<p><a href="#runner">Review the performance comparisons ↓</a></p><h1>Beyond')
Path('../performance-review.html').write_text(s)
