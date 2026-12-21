"""Synthetic educational data only. Run locally or in Colab, not in Databricks."""
import argparse, datetime as dt, hashlib, json, random
from pathlib import Path
UTC=dt.timezone.utc
REGIONS={"US-East","US-West","EU"}
DEVICES={"TV","Mobile","Web"}
def generate(path, sessions=10000, seed=42):
    rng=random.Random(seed)
    path.parent.mkdir(parents=True,exist_ok=True)
    origin=dt.datetime(2026,1,1,tzinfo=UTC)
    count=0; retries=0; invalid=0; accepted=0; late=0
    with path.open("w",encoding="utf-8") as f:
        def emit(event):
            nonlocal count
            f.write(json.dumps(event,separators=(",",":"))+"\n"); count+=1
        for i in range(sessions):
            start=origin+dt.timedelta(seconds=rng.randrange(7*86400))
            region=rng.choice(sorted(REGIONS)); device=rng.choice(sorted(DEVICES))
            base={"schema_version":1,"profile_id":f"p{rng.randrange(max(1,sessions//3)):07}","session_id":f"s{i:08}","region":region,"device":device,"title_id":f"t{rng.randrange(100):03}"}
            duration=rng.randint(60,7200); fail=rng.random() < (0.09 if device=="Mobile" else 0.035)
            specs=[("play_start",0,0)]
            if rng.random()<0.20: specs.append(("buffer",20,rng.randint(1,12)))
            specs.append(("play_error" if fail else "play_end",duration,0))
            for j,(kind,offset,buffer) in enumerate(specs):
                ts=start+dt.timedelta(seconds=offset)
                e={**base,"event_id":f"e{i:08}-{j}","event_type":kind,"event_ts":ts.isoformat(),"ingest_ts":(ts+dt.timedelta(seconds=rng.choice([1,2,8,45,600]))).isoformat(),"watch_seconds":duration if kind=="play_end" else 0,"buffer_seconds":buffer}
                emit(e); accepted+=1
                if (dt.datetime.fromisoformat(e["ingest_ts"])-ts).total_seconds()>300: late+=1
                if rng.random()<.025: emit(e); retries+=1
            if i%101==0: emit({**base,"event_id":f"bad{i}","event_type":"unknown"}); invalid+=1
    return {"raw_rows":count,"expected_valid_unique":accepted,"expected_exact_duplicates":retries,"expected_invalid_rows":invalid,"expected_late_unique_events":late}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sessions", type=int, default=10000)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--output", type=Path, default=Path("data/raw"))
    args=p.parse_args()
    if not 1<=args.sessions<=1000000: p.error("sessions must be 1 to 1,000,000")
    dataset_id=f"netflix_synthetic_s{args.sessions}_seed{args.seed}_v1"
    raw=args.output/(dataset_id+".jsonl")
    manifest=args.output/(dataset_id+"_manifest.json")
    counts=generate(raw,args.sessions,args.seed)
    h=hashlib.sha256()
    with raw.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    assert counts["raw_rows"]==counts["expected_valid_unique"]+counts["expected_exact_duplicates"]+counts["expected_invalid_rows"]
    data={"dataset_id":dataset_id,"synthetic":True,"schema_version":1,
          "seed":args.seed,"session_count":args.sessions,"file_name":raw.name,
          "file_size_bytes":raw.stat().st_size,"sha256":h.hexdigest(),
          "timezone":"UTC","late_threshold_seconds":300,
          "validation_scope":"Generator-injected labels; independently reconcile in Databricks. Invalid rows are valid JSON with missing fields and unknown event type.",
          **counts}
    manifest.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(data,indent=2))
if __name__=="__main__":
    main()
