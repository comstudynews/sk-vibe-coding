import importlib.util, json, os, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
dash=module("verify",ROOT/"solution/30-dashboard/verify.py")
brief=ROOT/"solution/31-briefing"
pub=module("publisher",brief/"scripts/publish.py")

class CourseTests(unittest.TestCase):
    def test_dashboard(self):
        data=json.loads((ROOT/"solution/30-dashboard/public/tasks.json").read_text(encoding="utf-8"))
        x=dash.summarize(data);self.assertEqual((x["total"],x["done"],x["rate"]),(5,3,60));self.assertEqual(x["teams"]["품질"],(2,1))
    def test_empty(self):self.assertEqual(dash.summarize([])["rate"],0)
    def test_duplicate(self):
        row={"id":1,"team":"A","title":"a","status":"todo"}
        with self.assertRaises(ValueError):dash.summarize([row,row])
    def test_bad_status(self):
        with self.assertRaises(ValueError):dash.summarize([{"id":1,"team":"A","title":"a","status":"bad"}])
    def test_safe_public_fields(self):
        data=json.loads((brief/"data/demo-source.json").read_text(encoding="utf-8"));data["secret"]="fake";data["schedule"][0]["extra"]="fake"
        out=pub.validate(data);self.assertEqual((len(out["schedule"]),len(out["issues"])),(2,2));self.assertNotIn("secret",out);self.assertNotIn("extra",out["schedule"][0]);self.assertEqual(out["source"],"demo")
    def test_missing_source(self):
        with self.assertRaises(ValueError):pub.validate({"date":"2026-12-15","schedule":[],"issues":[]})
    def test_date_and_duplicate_and_mcp_receipt(self):
        x=json.loads((brief/"data/demo-source.json").read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):pub.validate(x,"2026-12-16")
        x["issues"].append(x["issues"][0])
        with self.assertRaises(ValueError):pub.validate(x)
        x["issues"].pop();x["source"]="mcp"
        with self.assertRaises(ValueError):pub.validate(x)
        receipt={"tools":["get_schedule","list_open_tickets"],"data":x,"sha256":pub.digest(x)}
        self.assertEqual(pub.validate(x,receipt=receipt)["source"],"mcp")
        x["issues"][0]["title"]="wrong"
        with self.assertRaises(ValueError):pub.validate(x,receipt=receipt)
    def test_review_binding(self):
        import hashlib
        x=json.loads((brief/"data/demo-source.json").read_text(encoding="utf-8"))
        draft=pub.expected_draft(x)
        review={"source_sha256":pub.digest(x),"draft_sha256":hashlib.sha256(draft.encode()).hexdigest(),"facts":"pass","format":"pass"}
        pub.verify_review(x,draft,review)
        with self.assertRaises(ValueError):pub.verify_review(x,draft+"변경",review)
        wrong=draft.replace("일정 (2건)","일정 (999건)")
        review["draft_sha256"]=hashlib.sha256(wrong.encode()).hexdigest()
        with self.assertRaises(ValueError):pub.verify_review(x,wrong,review)
        review["facts"]="fail"
        with self.assertRaises(ValueError):pub.verify_review(x,draft,review)
    def test_demo_approval(self):
        import tempfile,shutil
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"brief";shutil.copytree(brief,root,ignore=shutil.ignore_patterns("output","__pycache__",".venv"))
            def run(args,stdin=""):
                return subprocess.run([sys.executable,*args],cwd=root,input=stdin,text=True,capture_output=True)
            file=root/"public/briefing.json";before=file.read_bytes()
            self.assertEqual(run(["scripts/make_demo_draft.py"]).returncode,0)
            args=["scripts/publish.py","data/demo-source.json","--date","2026-12-15","--demo"]
            self.assertEqual(run(args,"APPROVE\n").returncode,2)
            self.assertEqual(run(["scripts/record_review.py","data/demo-source.json"],"PASS\nPASS\n").returncode,0)
            self.assertEqual(run(args,"NO\n").returncode,1);self.assertEqual(file.read_bytes(),before)
            self.assertEqual(run(args,"APPROVE\n").returncode,0)
            self.assertEqual(json.loads(file.read_text())["source"],"demo")
    def test_mcp_failed_retry_blocks_old_approval(self):
        import tempfile,shutil,importlib.util
        if importlib.util.find_spec("mcp") is None:self.skipTest("MCP SDK 미설치")
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"brief";shutil.copytree(brief,root,ignore=shutil.ignore_patterns("output","__pycache__",".venv"))
            def run(*args,stdin=""):
                return subprocess.run([sys.executable,*args],cwd=root,input=stdin,text=True,capture_output=True,timeout=25)
            self.assertEqual(run("scripts/collect.py","2026-12-15").returncode,0)
            out=root/"output"; src=pub.read(out/"source.json")
            draft=out/"briefing-draft.md"
            draft.write_text(pub.expected_draft(src),encoding="utf-8")
            self.assertEqual(run("scripts/record_review.py","output/source.json",stdin="PASS\nPASS\n").returncode,0)
            args=("scripts/publish.py","output/source.json","--date","2026-12-15")
            self.assertEqual(run(*args,stdin="APPROVE\n").returncode,0)
            before=(root/"public/briefing.json").read_bytes()
            (root/"schedule_server.py").rename(root/"offline.py")
            self.assertNotEqual(run("scripts/collect.py","2026-12-15").returncode,0)
            self.assertEqual(pub.read(out/"lookup-status.json")["status"],"failed")
            self.assertFalse((out/"receipt.json").exists())
            self.assertNotEqual(run(*args,stdin="APPROVE\n").returncode,0)
            self.assertEqual((root/"public/briefing.json").read_bytes(),before)
    def test_recovery_baseline_files(self):
        import tempfile,shutil
        for folder in ("checkpoints/day01","checkpoints/day02","solution/30-dashboard"):
            with self.subTest(folder=folder), tempfile.TemporaryDirectory() as d:
                root=Path(d)/"dashboard"; shutil.copytree(ROOT/folder,root)
                subprocess.run(["git","init","-q","-b","main"],cwd=root,check=True)
                for f in ("index.html","style.css","app.mjs","model.mjs","tasks.json"):
                    self.assertTrue((root/"public"/f).is_file())
                subprocess.run(["git","add","PRD.md","wireframe.md","public"],cwd=root,check=True)
                subprocess.run(["git","-c","user.name=QA","-c","user.email=qa@example.invalid","commit","-qm","Baseline dashboard"],cwd=root,check=True)
                file=root/"public/app.mjs"; original=file.read_bytes()
                file.write_bytes(original+b"\n// test")
                subprocess.run(["git","restore","public/app.mjs"],cwd=root,check=True)
                self.assertEqual(file.read_bytes(),original)
    def test_review_fixtures_and_failed_retry(self):
        import tempfile,shutil
        for folder in ("checkpoints/day03","solution/31-briefing"):
            with self.subTest(folder=folder), tempfile.TemporaryDirectory() as d:
                root=Path(d)/"brief";shutil.copytree(ROOT/folder,root,ignore=shutil.ignore_patterns("output","__pycache__",".venv"))
                def run(script,*args,stdin=""):
                    return subprocess.run([sys.executable,"scripts/"+script,*args],cwd=root,input=stdin,text=True,capture_output=True,timeout=25)
                out=root/"output"; out.mkdir()
                draft=out/"briefing-draft.md"; review=out/"review.json"
                source=root/"data/demo-source.json"; public=root/"public/briefing.json"; original=public.read_bytes()
                normal=(root/"fixtures/briefing-draft-normal.md").read_text(encoding="utf-8")
                wrong=(root/"fixtures/briefing-draft-wrong.md").read_text(encoding="utf-8")
                self.assertEqual(normal,pub.expected_draft(pub.read(source)))
                self.assertIn("999건",wrong); self.assertIn("T999",wrong); self.assertNotIn("## 근거",wrong)
                for failure in ("missing_draft","wrong","missing_source","bad_json","wrong_type","eof"):
                    draft.write_text(normal,encoding="utf-8")
                    self.assertEqual(run("record_review.py","data/demo-source.json",stdin="PASS\nPASS\n").returncode,0)
                    target="data/demo-source.json"; stdin="PASS\nPASS\n"
                    if failure=="missing_draft": draft.unlink()
                    if failure=="wrong": draft.write_text(wrong,encoding="utf-8")
                    if failure=="missing_source": target="data/missing.json"
                    if failure in ("bad_json","wrong_type"):
                        target="output/bad.json";(root/target).write_text("{" if failure=="bad_json" else "[]",encoding="utf-8")
                    if failure=="eof": stdin=""
                    result=run("record_review.py",target,stdin=stdin)
                    self.assertEqual(result.returncode,2,(failure,result.stderr));self.assertNotIn("Traceback",result.stderr)
                    self.assertFalse(review.exists())
                    self.assertEqual(run("publish.py","data/demo-source.json","--date","2026-12-15","--demo",stdin="APPROVE\n").returncode,2)
                    self.assertEqual(public.read_bytes(),original)
                self.assertEqual(run("make_demo_draft.py").returncode,0)
                self.assertEqual(draft.read_text(encoding="utf-8"),normal)
                self.assertEqual(run("record_review.py","data/demo-source.json",stdin="PASS\nPASS\n").returncode,0)
                args=("data/demo-source.json","--date","2026-12-15","--demo")
                self.assertEqual(run("publish.py",*args,stdin="NO\n").returncode,1)
                self.assertEqual(public.read_bytes(),original)
                self.assertEqual(run("publish.py",*args,stdin="APPROVE\n").returncode,0)
    def test_guard(self):
        env={**os.environ,"CLAUDE_PROJECT_DIR":str(brief)}
        for path,expected in [("protected/sample.txt",2),("data/tickets.json",2),("public/briefing.json",2),("output/receipt.json",2),("output/review.json",2),("scripts/publish.py",2),("output/test.md",0),("../outside.txt",2)]:
            with self.subTest(path=path):
                result=subprocess.run([sys.executable,str(brief/"scripts/guard.py")],cwd=brief,input=json.dumps({"tool_input":{"file_path":path}}),text=True,capture_output=True,env=env)
                self.assertEqual(result.returncode,expected)
    def test_bad_guard_event(self):
        result=subprocess.run([sys.executable,str(brief/"scripts/guard.py")],input="{}",text=True,capture_output=True)
        self.assertEqual(result.returncode,2)
if __name__=="__main__":unittest.main()
