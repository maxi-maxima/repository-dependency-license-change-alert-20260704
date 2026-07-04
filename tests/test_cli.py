import json, subprocess, sys, pathlib

def test_license_alert_detects_denied(tmp_path):
    b=tmp_path/'before.json'; a=tmp_path/'after.json'
    b.write_text(json.dumps([{'name':'safe','version':'1','license':'MIT'}]))
    a.write_text(json.dumps([{'name':'safe','version':'2','license':'MIT'},{'name':'copyleft','version':'1','license':'AGPL-3.0'}]))
    r=subprocess.run([sys.executable,'repository_dependency_license_change_alert.py',str(b),str(a)],cwd=pathlib.Path(__file__).parents[1],text=True,capture_output=True)
    assert r.returncode==1
    assert 'copyleft' in r.stdout
