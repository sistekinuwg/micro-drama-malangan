"""Klono EP01 Gemini TTS integration. Plan is offline; live calls require explicit execute."""
import argparse, base64, hashlib, io, json, os, shutil, subprocess, sys, wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = "gemini-3.8-flash-tts"
RATE = 48000
DURATION = 120
# Prior Sound policy holds must not be bypassed via alternate voice or provider.
ELIGIBLE = {"KLONO-01-S02-L01": "Ibu", "KLONO-01-S09-L01": "Pengawas",
            "KLONO-01-S10-L01": "Sistem", "KLONO-01-S12-L01": "Mentor"}
HELD = {"Arga", "Nara", "Pelaku"}

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_json(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    tmp.replace(path)

def load_plan():
    canon = read_json(HERE.parent/"gemini_tts_lines.json")["lines"]
    prior = {r["id"]:r for r in read_json(HERE.parent/"voiceover/KLONO_EP01_TIMELINE_120s.json")["lines"]}
    voices = read_json(HERE/"voice_registry.json")["voices"]
    assert len(canon)==13 and len(prior)==13 and len({l["id"] for l in canon})==13
    plan=[]
    for row in canon:
        id, speaker = row["id"], row["speaker"]
        old=prior[id]
        if row["text"] != old["text"] or speaker != old["speaker"]:
            raise ValueError("Canon/checkpoint mismatch")
        eligible=ELIGIBLE.get(id)==speaker and speaker not in HELD and old["status"]=="rendered_technical_QA_only"
        a,b=map(float,row["relative_slot_seconds"].split("–"))
        start, end=row["scene_start"]+a, row["scene_start"]+b
        if not (0<=start<end<=DURATION):
            raise ValueError("Invalid timeline slot")
        plan.append({"id":id,"speaker":speaker,"text":row["text"],
                     "style":row["expressive_direction"].strip("<>")+"; Natural Indonesian, dry speech only.",
                     "start":start,"end":end,"scene_end":row["scene_end"],
                     "voice":voices[speaker]["voice"] if eligible else None,
                     "status":"eligible_not_rendered" if eligible else "held_previous_block"})
    assert sum(x["status"]=="eligible_not_rendered" for x in plan)==4
    return plan

def request_args(row):
    if ELIGIBLE.get(row["id"])!=row["speaker"] or row["status"]!="eligible_not_rendered" or not row["voice"]:
        raise ValueError("Held/invalid dialogue; no API request")
    return dict(model=MODEL, input=[{"type":"user_input","content":[{
        "type":"text","text":row["text"],
        "annotations":[{"type":"speech_metadata","style":row["style"]}]
    }]}],response_format={"type":"audio"},generation_config={"speech_config":[{"voice":row["voice"]}]})

def get_wav(client,row):
    interaction=client.interactions.create(**request_args(row))
    block=interaction.output_audio
    if block is None or not block.data:
        raise RuntimeError("No output audio; stop, do not retry automatically")
    payload=base64.b64decode(block.data,validate=True)
    with wave.open(io.BytesIO(payload),"rb") as w:
        if w.getnframes()<=0 or w.getsampwidth()!=2 or w.getcomptype()!="NONE":
            raise ValueError("Expected nonempty PCM16 WAV")
    return payload

def ffmpeg(*args):
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("Install FFmpeg before exporting")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-n",*map(str,args)],check=True)

def convert(source,target):
    ffmpeg("-i",source,"-ar",RATE,"-ac",1,"-c:a","pcm_s16le",target)
    ffmpeg("-i",target,"-codec:a","libmp3lame","-b:a","192k",target.with_suffix(".mp3"))

def render(plan, out, selected):
    if not os.environ.get("GEMINI_API_KEY"):
        raise RuntimeError("Set GEMINI_API_KEY in local environment")
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("FFmpeg required")
    from google import genai
    client=genai.Client(api_key=os.environ["GEMINI_API_KEY"],http_options={"api_version":"v1beta","timeout":120000})
    journal=out/"render_journal.json"
    log=read_json(journal) if journal.exists() else {}
    for row in plan:
        if row["status"]!="eligible_not_rendered" or (selected and row["id"]!=selected):
            continue
        key=row["id"]
        if key in log or (out/f"{key}.wav").exists():
            print(f"{key}: existing/pending; not resubmitted")
            continue
        log[key]={"status":"submitted_or_unknown","voice":row["voice"],"model":MODEL}
        write_json(journal,log)
        raw=out/f"{key}.source.wav"
        try:
            raw.write_bytes(get_wav(client,row))
            convert(raw,out/f"{key}.wav")
        except Exception:
            log[key]["status"]="stopped_uncertain_or_error"
            write_json(journal,log)
            raise
        with wave.open(str(out/f"{key}.wav"),"rb") as w:
            seconds=w.getnframes()/w.getframerate()
        log[key].update(status="rendered_needs_listening",duration_seconds=seconds,
                        sha256=hashlib.sha256((out/f"{key}.wav").read_bytes()).hexdigest())
        write_json(journal,log)

def assemble(plan,out,approved_path=None):
    # Explicit review file maps line IDs to approved inputs. For held dialogue,
    # only authentic user-supplied recordings can be included, never alternate TTS.
    approved=read_json(approved_path) if approved_path else {}
    master=bytearray(DURATION*RATE*2)
    used=[]
    results=[]
    journal=read_json(out/"render_journal.json") if (out/"render_journal.json").exists() else {}
    for row in plan:
        id=row["id"]
        result={"id":id,"speaker":row["speaker"],"start":row["start"],"end":row["end"],
                "status":"silent_unapproved","source":None}
        item=approved.get(id)
        if item:
            source=item.get("source")
            if source=="gemini":
                if row["status"]!="eligible_not_rendered" or journal.get(id,{}).get("status")!="rendered_needs_listening":
                    raise ValueError(f"{id} not eligible/verified Gemini output")
                f=out/f"{id}.wav"
                if hashlib.sha256(f.read_bytes()).hexdigest()!=journal[id]["sha256"]:
                    raise ValueError(f"{id} audio hash mismatch")
            elif source=="user_recording":
                # User must affirm provenance and review before this manual import.
                if item.get("attestation")!="user_supplied_authorized_recording":
                    raise ValueError(f"{id} missing user provenance")
                f=Path(item["wav"])
            else:
                raise ValueError(f"{id}: invalid source")
            with wave.open(str(f),"rb") as w:
                if (w.getframerate(),w.getnchannels(),w.getsampwidth())!=(RATE,1,2):
                    raise ValueError(f"{id}: approved WAV must be 48kHz mono PCM16")
                data=w.readframes(w.getnframes())
            a=round(row["start"]*RATE)*2
            b=a+len(data)
            if not data or b>round(row["end"]*RATE)*2 or any(a<y and b>x for x,y in used):
                result.update(status="excluded_slot_overrun_or_overlap")
            else:
                master[a:b]=data
                used.append((a,b))
                result.update(status="placed_reviewed",source=source,actual_end=b/(2*RATE),duration=len(data)/(2*RATE))
        elif row["status"]=="held_previous_block":
            result["status"]="silent_held_previous_block"
        results.append(result)
    n=sum(r["status"]=="placed_reviewed" for r in results)
    label=f"KLONO_EP01_MASTER_{n}of13_120s_DRAFT"
    p=out/(label+".wav")
    if p.exists() or p.with_suffix(".mp3").exists():
        raise FileExistsError("Master exists; preserve it and use a new output directory")
    with wave.open(str(p),"wb") as w:
        w.setparams((1,2,RATE,0,"NONE","not compressed"))
        w.writeframes(master)
    ffmpeg("-i",p,"-codec:a","libmp3lame","-b:a","192k",p.with_suffix(".mp3"))
    write_json(out/(label+".json"),{"status":"draft_review_required","duration_seconds":DURATION,
            "placed_lines":n,"total_lines":13,"lines":results})
    return n

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=["plan","render","assemble"])
    p.add_argument("--out",type=Path,default=HERE/"output")
    p.add_argument("--line",choices=list(ELIGIBLE))
    p.add_argument("--execute",action="store_true",help="Authorize live API call(s), may incur billing")
    p.add_argument("--approved",type=Path,help="Human-reviewed recording mapping for assembly")
    args=p.parse_args()
    plan=load_plan()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.command=="plan":
        write_json(args.out/"production_plan.json",{"model":MODEL,"total":13,"eligible":4,"held":9,"lines":plan})
        print("13 planned; 4 eligible; 9 held; no API calls")
    elif args.command=="render":
        if not args.execute:
            p.error("Render requires --execute; use plan for dry run")
        render(plan,args.out,args.line)
    else:
        if not args.approved:
            p.error("Assembly requires a human-reviewed --approved JSON file")
        print(f"Master: {assemble(plan,args.out,args.approved)}/13, exact 120 seconds, draft")
if __name__=="__main__":
    main()
