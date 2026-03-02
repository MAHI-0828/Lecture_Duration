import pandas as pd, os, json, asyncio
from audio import analyze_recording, extract_mp4

BASE="jobs"

async def process_job(job,csv_path):
    df=pd.read_csv(csv_path)
    rows=df.to_dict("records")

    results=[]
    total=len(rows)

    for i,row in enumerate(rows,1):
        lecture=row.get("lecture_id")
        link=row.get("play_link")

        mp4=extract_mp4(link)
        result=await analyze_recording(mp4,lecture)
        results.append(result)

        json.dump({"done":i,"total":total},open(f"{BASE}/{job}/status.json","w"))

    pd.DataFrame(results).to_csv(f"{BASE}/{job}/output.csv",index=False)