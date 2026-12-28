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
    def test_guard(self):
        env={**os.environ,"CLAUDE_PROJECT_DIR":str(brief)}
        for path,expected in [("protected/sample.txt",2),("data/tickets.json",2),("public/briefing.json",2),("output/test.md",0),("../outside.txt",2)]:
            with self.subTest(path=path):
                result=subprocess.run([sys.executable,str(brief/"scripts/guard.py")],cwd=brief,input=json.dumps({"tool_input":{"file_path":path}}),text=True,capture_output=True,env=env)
                self.assertEqual(result.returncode,expected)
    def test_bad_guard_event(self):
        result=subprocess.run([sys.executable,str(brief/"scripts/guard.py")],input="{}",text=True,capture_output=True)
        self.assertEqual(result.returncode,2)
if __name__=="__main__":unittest.main()
