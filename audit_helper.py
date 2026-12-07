import json, os, torch

def audit_nb(name, path):
    print('==============================')
    print(name + ': ' + path)
    print('==============================')
    if not os.path.exists(path):
        print('FILE NOT FOUND')
        return
    with open(path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    print('Total cells:', len(nb['cells']))
    for i, c in enumerate(nb['cells']):
        src = ''.join(c.get('source', []))
        if any(k in src.lower() for k in ['yolo', 'train', 'model =', 'model=']):
            for line in src.split('\n'):
                if any(k in line.lower() for k in ['model =', 'yolo(', 'model.train', 'epochs', 'imgsz', 'batch', 'data=']):
                    print(f'Cell {i} Code:', line.strip())
        for out in c.get('outputs', []):
            text = ''.join(out.get('text', []))
            for line in text.split('\n'):
                if any(k in line for k in ['all', 'pothole', 'crack', 'bin', 'trash', 'manhole', 'bump', 'mAP50', 'Speed:']):
                    if len(line.strip()) > 0:
                        print(f'Cell {i} Out:', line.strip())

def audit_pt(name, path):
    print('------------------------------')
    print('Model weights:', name, path)
    if not os.path.exists(path):
        print('NOT FOUND')
        return
    try:
        ckpt = torch.load(path, map_location='cpu')
        print('Keys in ckpt:', list(ckpt.keys()) if isinstance(ckpt, dict) else type(ckpt))
        if isinstance(ckpt, dict):
            if 'epoch' in ckpt: print('Epoch:', ckpt['epoch'])
            if 'best_fitness' in ckpt: print('Best fitness:', ckpt['best_fitness'])
            if 'model' in ckpt:
                m = ckpt['model']
                print('Model class:', type(m))
                if hasattr(m, 'names'): print('Class names:', m.names)
                if hasattr(m, 'yaml'): print('Model yaml:', m.yaml)
            if 'train_args' in ckpt:
                args = ckpt['train_args']
                print('Train args keys/sample:', {k: args[k] for k in list(args.keys())[:10]} if isinstance(args, dict) else args)
    except Exception as e:
        print('Error loading pt:', e)

audit_nb('POTHOLE', 'ai-service/models/pothole/FINAL_POTHOLE_100E.ipynb')
audit_nb('ROAD CRACK', 'ai-service/models/road-crack/ROAD_CRACK_DETECTION_1_PATCHED.ipynb')
audit_nb('TRASH', 'ai-service/models/trash/FINAL_TRASH_ON_ROAD_100E.ipynb')

audit_pt('POTHOLE PT', 'ai-service/models/pothole/best.pt')
audit_pt('ROAD CRACK PT', 'ai-service/models/road-crack/best.pt')
audit_pt('TRASH PT', 'ai-service/models/trash/best.pt')
