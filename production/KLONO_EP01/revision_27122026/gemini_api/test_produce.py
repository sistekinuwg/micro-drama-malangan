import base64, io, json, tempfile, unittest, wave
from unittest.mock import Mock
from pathlib import Path
import produce as p
class TestPipeline(unittest.TestCase):
    def test_plan_and_gate(self):
        plan=p.load_plan()
        self.assertEqual(len(plan),13)
        self.assertEqual(sum(r["status"]=="held_previous_block" for r in plan),9)
        for row in plan:
            if row["status"]=="held_previous_block":
                with self.assertRaises(ValueError): p.request_args(row)
            else:
                args=p.request_args(row)
                self.assertEqual(args["input"][0]["content"][0]["text"],row["text"])
                self.assertEqual(args["generation_config"]["speech_config"][0]["voice"],row["voice"])
    def test_mock_wav(self):
        row=next(r for r in p.load_plan() if r["status"]=="eligible_not_rendered")
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setparams((1,2,24000,0,"NONE","not compressed"))
            w.writeframes(b"\0\0"*2400)
        mock=Mock()
        mock.interactions.create.return_value.output_audio.data=base64.b64encode(b.getvalue()).decode()
        self.assertEqual(p.get_wav(mock,row),b.getvalue())
        mock.interactions.create.assert_called_once()
    def test_empty_master_exact(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td)
            self.assertEqual(p.assemble(p.load_plan(),d),0)
            f=next(d.glob("*.wav"))
            with wave.open(str(f),"rb") as w:
                self.assertEqual(w.getnframes(),120*48000)
            m=json.loads(next(d.glob("*.json")).read_text())
            self.assertEqual(len(m["lines"]),13)
            self.assertEqual(sum(x["status"]=="silent_held_previous_block" for x in m["lines"]),9)
if __name__=="__main__": unittest.main()
