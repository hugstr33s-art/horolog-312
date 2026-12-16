"""Start the bundled Horolog application. Requires the matching CPython and scientific libraries."""
import sys, os, hashlib, subprocess, io, platform, zipfile, tempfile
from pathlib import Path
EXPECTED={'windows': 'bb64bbfecfb9bb23b6205e7b4c8aec96f11bc329a660c54ce4fb7300c00d913e', 'linux': '0987ccb57f11b263c3c5b4b32c892f5a91c52b357e25cd808936fcd2b62bee94'}
def main():
    target={'win32':('windows',(3,12)),'linux':('linux',(3,11))}.get(sys.platform)
    if not target or sys.implementation.name!='cpython' or sys.version_info[:2]!=target[1] or platform.machine().lower() not in ('amd64','x86_64') or sys.maxsize<2**32:
        raise SystemExit('Use x86-64 Windows CPython 3.12 or Linux CPython 3.11.')
    key=target[0]
    fn=Path(__file__).resolve().parent/'runtime'/(key+'.bin')
    if not fn.is_file():raise SystemExit('Extract the '+key+' distribution, including the runtime folder.')
    b=fn.read_bytes()
    if hashlib.sha256(b).hexdigest()!=EXPECTED[key]:
        raise SystemExit('Runtime checksum mismatch. Extract a fresh copy.')
    if sys.argv[1:]==['verify']:
        print('SHA-256 verified',EXPECTED[key])
        return 0
    env=os.environ.copy()
    for x in ('PYTHONPATH','PYTHONHOME','PYTHONSAFEPATH'):env.pop(x,None)
    env.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1')
    with tempfile.TemporaryDirectory(prefix='horolog-') as d:
        with zipfile.ZipFile(io.BytesIO(b)) as z:z.extractall(d)
        code="""import sys
sys.path[0]=sys.argv.pop(1)
sys.argv[0]='run.py'
try:
    import horolog
    if sys.argv[1:]==['native']:
        from checks import test
        test()
    else:
        horolog.main()
except (ArithmeticError,ValueError,RuntimeError,ImportError,KeyError,OSError) as exc:
    sys.exit('Stopped. '+str(exc))"""
        return subprocess.run([sys.executable,'-s','-B','-X','utf8','-c',code,d,*sys.argv[1:]],env=env).returncode
if __name__=='__main__':raise SystemExit(main())
