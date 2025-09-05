# See README for usage; exports notebook to HTML via nbconvert.
import sys, subprocess, shutil
if len(sys.argv)<2:
    print('Usage: python scripts/export_html.py notebooks/currency_trends.ipynb'); raise SystemExit(1)
nb_path=sys.argv[1]
if shutil.which('jupyter') is None:
    subprocess.check_call([sys.executable,'-m','pip','install','jupyter'])
subprocess.check_call([sys.executable,'-m','jupyter','nbconvert','--to','html',nb_path])
print('Export complete.')