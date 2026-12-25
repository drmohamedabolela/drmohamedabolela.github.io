#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فحص أمان النشر: قاعدة الساق الواحدة.

القاعدة (تعليمات د. محمد عبر الإنستنكت، ٢٥ ديسمبر ٢٠٢٦):
  ساق واحدة لوحدها (ألم أو تورم أو احمرار) = تقييم عاجل في نفس اليوم عند الدكتور، مش إسعاف.
  مع ضيق نفس مفاجئ أو ألم صدر أو إغماء = إسعاف فورًا.

الفحص بيرفض أي جملة فيها كلمة ساق (أو leg بالإنجليزي) + كلمة إسعاف/طوارئ (ambulance/emergency)
إلا لو:
  (أ) الجملة بتقول صراحة إن الساق لوحدها مش إسعاف، أو
  (ب) الإسعاف مربوط في نفس الجملة بضيق نفس / ألم صدر / إغماء (شرط الأعراض التنفسية).

الاستخدام:
  python3 .github/scripts/safety_check.py            # كل صفحات الموقع
  python3 .github/scripts/safety_check.py a.html b.html
كود الخروج 1 = فيه مخالفة، امنع النشر.
"""
import re, sys, glob, os

LEG = ['ساق', 'الساق', 'بساق', 'ساقه', 'ساقها', 'ساقين', 'السمانة']
AMB = ['إسعاف', 'الطوارئ', 'طوارئ']
RESP = ['ضيق نفس', 'ضيق النفس', 'ضيق في النفس', 'ألم صدر', 'ألم في الصدر', 'الصدر',
        'إغماء', 'الإغماء', 'فقدان الوعي', 'فقدان وعي']
COND = ['معاها', 'معاه', 'معاهم', 'مع ضيق', 'مع ألم', 'مصاحب', 'يصاحب', 'صاحبتها', 'مع أعراض']
NEG = ['مش إسعاف', 'مش حالة إسعاف', 'ليس إسعاف', 'لا إسعاف', 'مش سبب للإسعاف',
       'مش طوارئ', 'ليست إسعاف', 'مش محتاجة إسعاف', 'حتى لو الساق سليمة',
       'حتى بدون أي ألم أو تورم في الساق', 'حتى لو لم يكن هناك أي ألم أو تورم في الساق',
       'مراجعة عاجلة', 'تقييم عاجل', 'مراجعة في نفس اليوم', 'تقييم في نفس اليوم']

LEG_EN = ['one leg', 'a leg', 'the leg', 'leg pain', 'leg swelling', 'swollen leg',
          'painful leg', 'in the leg', 'calf']
AMB_EN = ['ambulance', 'emergency room', 'emergency care', 'a&e', 'the er']
RESP_EN = ['shortness of breath', 'breathless', 'chest pain', 'fainting', 'faint',
           'collapse', 'loss of consciousness']
COND_EN = ['comes with', 'come with', 'along with', 'accompanied', 'together with',
           'if the painful', 'if the swollen', 'if it']
NEG_EN = ['not an ambulance', 'not ambulance', 'no ambulance', 'rather than an ambulance',
          'not a reason to call an ambulance', 'not a medical emergency',
          'is not an emergency', 'not an emergency',
          'even without any pain or swelling in the leg', 'even if the leg is fine',
          'even without a painful or swollen leg', 'urgent same-day review',
          'same-day review', 'same day review', 'urgent review']

def visible_text(html):
    t = re.sub(r'<script.*?</script>', ' ', html, flags=re.S | re.I)
    t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'</(p|li|h1|h2|h3|h4|h5|div|section|td|th|tr|ul|ol)>', '. ', t, flags=re.I)
    t = re.sub(r'<br\s*/?>', '. ', t, flags=re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('&nbsp;', ' ').replace('&amp;', '&')
    return re.sub(r'[ \t]+', ' ', t)

def sentences(text):
    parts = re.split(r'(?<=[.!?؟۔])\s+|\n+', text)
    return [p.strip() for p in parts if p.strip()]

def check(path):
    html = open(path, encoding='utf8', errors='ignore').read()
    bad = []
    for s in sentences(visible_text(html)):
        low = s.lower()
        ar = any(k in s for k in LEG) and any(k in s for k in AMB)
        en = any(k in low for k in LEG_EN) and any(k in low for k in AMB_EN)
        if not (ar or en):
            continue
        if any(k in s for k in NEG) or any(k in low for k in NEG_EN):
            continue
        resp = any(k in s for k in RESP) or any(k in low for k in RESP_EN)
        cond = any(k in s for k in COND) or any(k in low for k in COND_EN)
        if resp and cond:
            continue
        bad.append(s[:300])
    return bad

def main(argv):
    files = argv[1:] or sorted(
        p for p in glob.glob('**/*.html', recursive=True)
        if not p.startswith(('.git/', '.github/'))
    )
    total = 0
    for f in files:
        if not os.path.isfile(f):
            continue
        bad = check(f)
        for b in bad:
            print(f"VIOLATION {f}: {b}")
            total += 1
    print(f"checked {len(files)} files, violations: {total}")
    return 1 if total else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
