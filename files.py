import json
import  os
def get_category():
    p = "category.json"
    assert os.path.exists(p)
    with open(p, "r") as file:
        return json.load(file)

def check_slug(slug: str):
    slugs = list(open("slugs.txt" , "r").read().split("\n"))
    if slug in slugs:
        return True
    else:
        open("slugs.txt" , "a").write(slug+"\n")
        return False

def insert_product(data_type, data):
    if False == os.path.exists(f"outputs/{data_type}.jsonl"):
        open(f"outputs/{data_type}.jsonl", "w").write("")
    with open(f"outputs/{data_type}.jsonl", "a") as f:
        f.write(json.dumps(data))
        f.write("\n")
        
        
        
        
def progress(thread_id , index=None ):
    progres = json.load(open("progress.json" , "r" , encoding="utf-8"))
    if index is not None:
        progres[thread_id] = index
        json.dump( progres , open("progress.json" , "w" ,  encoding="utf-8"))
        return index
    else:
        if thread_id in progres:
            return progres[thread_id]
        else:
            return 0 
            

