"""Download only the chosen cases (and meta.csv) from the TotalSegmentator v3.0.0 Zenodo archives, using HTTP range requests.
Usage: python3 fetch_cases.py WORKDIR      (needs: pip install remotezip nibabel scipy pandas pillow)"""
import os, sys
from remotezip import RemoteZip
URLS = {'ct': 'https://zenodo.org/records/22688904/files/Totalsegmentator_dataset_v300.zip?download=1',
        'mr': 'https://zenodo.org/records/22688334/files/TotalsegmentatorMRI_dataset_v300.zip?download=1'}
CASES = {'ct': ['s0777', 's1159', 's0790', 's1845', 's1580', 's1621', 's1700', 's1194', 's0849', 's0021', 's1278', 's0788', 's0115', 's0977', 's1052', 's1338', 's0030', 's0119', 's1121'],
         'mr': ['s1036', 's1112', 's0682', 's0854', 's0055', 's0761', 's0378', 's0428', 's0593', 's0607', 's0390', 's0146', 's0076', 's0431', 's0288', 's0118', 's0511', 's0219', 's0206', 's0557', 's0398', 's0379', 's0134']}
work = sys.argv[1]
for k, subs in CASES.items():
    with RemoteZip(URLS[k], headers={'User-Agent': 'curl/8'}) as z:
        open(os.path.join(work, f'{k}_meta.csv'), 'wb').write(z.read('Totalsegmentator_dataset_v300/meta.csv'))
        for s in subs:
            if os.path.isdir(os.path.join(work, f'{k}_{s}')):
                continue
            for n in z.namelist():
                if f'/{s}/' in n and n.endswith('.nii.gz'):
                    out = os.path.join(work, f'{k}_{s}', n.split(f'/{s}/')[1])
                    os.makedirs(os.path.dirname(out), exist_ok=True)
                    open(out, 'wb').write(z.read(n))
            print(k, s, flush=True)
