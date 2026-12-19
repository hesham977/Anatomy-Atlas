"""Names, groups and colours for TotalSegmentator labels.
English names follow the atlas convention (Terminologia Anatomica / FMA English), matching data/names.json where possible."""
import re

ORD = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh', 'Eighth', 'Ninth', 'Tenth', 'Eleventh', 'Twelfth']
GROUP_COLOR = {
    'bone': '#e2c48c', 'cartilage': '#7fc7a4', 'muscle': '#c4544a', 'artery': '#ff4545', 'vein': '#4d82f0',
    'heart': '#d8605e', 'resp': '#79c9e0', 'dig': '#e8a064', 'uro': '#e4c456', 'repro': '#e08fb4',
    'endo': '#d68ad9', 'nerve': '#f6d65a', 'finding': '#ffffff',
}
FIXED = {
    'spleen': ('Spleen', 'dig'), 'liver': ('Liver', 'dig'), 'gallbladder': ('Gallbladder', 'dig'),
    'stomach': ('Stomach', 'dig'), 'pancreas': ('Pancreas', 'dig'), 'esophagus': ('Esophagus', 'dig'),
    'small_bowel': ('Small intestine (jejunum and ileum)', 'dig'), 'duodenum': ('Duodenum', 'dig'), 'colon': ('Colon', 'dig'),
    'trachea': ('Trachea', 'resp'), 'lung_left': ('Left lung', 'resp'), 'lung_right': ('Right lung', 'resp'),
    'lung_upper_lobe_left': ('Superior lobe of left lung', 'resp'), 'lung_lower_lobe_left': ('Inferior lobe of left lung', 'resp'),
    'lung_upper_lobe_right': ('Superior lobe of right lung', 'resp'), 'lung_middle_lobe_right': ('Middle lobe of right lung', 'resp'),
    'lung_lower_lobe_right': ('Inferior lobe of right lung', 'resp'),
    'thyroid_gland': ('Thyroid gland', 'endo'),
    'adrenal_gland_left': ('Left suprarenal (adrenal) gland', 'endo'), 'adrenal_gland_right': ('Right suprarenal (adrenal) gland', 'endo'),
    'kidney_left': ('Left kidney', 'uro'), 'kidney_right': ('Right kidney', 'uro'), 'urinary_bladder': ('Urinary bladder', 'uro'),
    'kidney_cyst_left': ('Cyst of left kidney (finding)', 'finding'), 'kidney_cyst_right': ('Cyst of right kidney (finding)', 'finding'),
    'prostate': ('Prostate', 'repro'),
    'heart': ('Heart', 'heart'), 'atrial_appendage_left': ('Left auricle (left atrial appendage)', 'heart'),
    'aorta': ('Aorta', 'artery'), 'brachiocephalic_trunk': ('Brachiocephalic trunk', 'artery'),
    'pulmonary_vein': ('Pulmonary veins', 'vein'), 'superior_vena_cava': ('Superior vena cava', 'vein'),
    'inferior_vena_cava': ('Inferior vena cava', 'vein'), 'portal_vein_and_splenic_vein': ('Hepatic portal vein and splenic vein', 'vein'),
    'brain': ('Brain', 'nerve'), 'spinal_cord': ('Spinal cord', 'nerve'),
    'skull': ('Skull', 'bone'), 'sternum': ('Sternum', 'bone'), 'sacrum': ('Sacrum', 'bone'),
    'vertebrae': ('Vertebrae', 'bone'), 'costal_cartilages': ('Costal cartilages', 'cartilage'),
    'intervertebral_discs': ('Intervertebral discs', 'cartilage'),
    'vertebrae_C1': ('Atlas (C1)', 'bone'), 'vertebrae_C2': ('Axis (C2)', 'bone'),
    'vertebrae_C7': ('Seventh cervical vertebra (vertebra prominens)', 'bone'),
    'vertebrae_L6': ('Sixth lumbar vertebra (L6, transitional)', 'bone'),
}
SIDED = {   # key stem -> (English name without side, group)
    'subclavian_artery': ('subclavian artery', 'artery'), 'common_carotid_artery': ('common carotid artery', 'artery'),
    'iliac_artery': ('iliac artery', 'artery'), 'iliac_vena': ('iliac vein', 'vein'), 'brachiocephalic_vein': ('brachiocephalic vein', 'vein'),
    'humerus': ('humerus', 'bone'), 'scapula': ('scapula', 'bone'), 'clavicula': ('clavicle', 'bone'), 'femur': ('femur', 'bone'),
    'hip': ('hip bone', 'bone'),
    'gluteus_maximus': ('gluteus maximus', 'muscle'), 'gluteus_medius': ('gluteus medius', 'muscle'), 'gluteus_minimus': ('gluteus minimus', 'muscle'),
    'autochthon': ('deep (intrinsic) back muscles', 'muscle'), 'iliopsoas': ('iliopsoas', 'muscle'),
}
REGION = {'C': ('cervical', 7), 'T': ('thoracic', 12), 'L': ('lumbar', 5)}


def describe(key):
    if key in FIXED:
        return FIXED[key]
    m = re.fullmatch(r'vertebrae_([CTL])(\d+)', key)
    if m:
        r, n = m.group(1), int(m.group(2))
        return (f'{ORD[n - 1]} {REGION[r][0]} vertebra ({r}{n})', 'bone')
    m = re.fullmatch(r'rib_(left|right)_(\d+)', key)
    if m:
        return (f'{m.group(1).capitalize()} {ORD[int(m.group(2)) - 1].lower()} rib', 'bone')
    m = re.fullmatch(r'(.+)_(left|right)', key)
    if m and m.group(1) in SIDED:
        n, g = SIDED[m.group(1)]
        return (f'{m.group(2).capitalize()} {n}', g)
    return (key.replace('_', ' ').capitalize(), 'finding')
