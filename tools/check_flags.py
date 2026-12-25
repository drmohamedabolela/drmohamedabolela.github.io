#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publish gate for the medical-tourism series.

Rule (mandatory, from 2026-12-25):
  New pain / swelling / redness in ONE leg on its own = urgent same-day medical assessment.
  Only when it comes WITH sudden shortness of breath, chest pain or fainting does it become
  an emergency (ambulance / A&E).

The gate fails if any sentence mentions a leg AND an emergency response without the
respiratory/cardiac/fainting condition that justifies the emergency.
Usage: python3 check_flags.py <html file> [<html file> ...]
Exit code 0 = pass, 1 = violation.
"""
import re, sys

LEG = re.compile(r'(ساق|ساقين|الساق|leg|legs)', re.I)
EMERGENCY = re.compile(r'(إسعاف|الإسعاف|طوارئ|الطوارئ|emergency|ambulance|A&E)', re.I)
RESP = re.compile(r'(ضيق\s*(في\s*)?(ال)?نفس|ألم\s*(في\s*)?(ال)?صدر|ألم\s*صدر|إغماء|فقدان\s*الوعي|'
                  r'shortness of breath|breathless|chest pain|fainting|unconscious|passed out)', re.I)
CONDITION = re.compile(r'(معاه|معاها|معهم|مصاحب|comes with|accompanied by|along with|if it comes)', re.I)
SAME_DAY = re.compile(r'(نفس\s*اليوم|عاجل|في\s*اليوم|same day|urgent|promptly)', re.I)
# sentences that mention the leg only to say the emergency stands even without leg signs
EXEMPT = re.compile(r'(حتى لو[^.]{0,60}ساق|الساق سليمة|حتى بدون[^.]{0,60}ساق|بدون أي ألم أو تورم في الساق|'
                    r'even if the leg|even without[^.\n]{0,60}leg|leg is fine|no pain or swelling in the leg)', re.I)

def sentences(text):
    plain = re.sub(r'<script.*?</script>', ' ', text, flags=re.S)
    plain = re.sub(r'<[^>]+>', ' ', plain)
    plain = re.sub(r'\s+', ' ', plain)
    return [x.strip() for x in re.split(r'(?<=[.؟!])\s+', plain) if x.strip()]

def check(path):
    bad = []
    for s in sentences(open(path, encoding='utf8').read()):
        if LEG.search(s) and EMERGENCY.search(s):
            ok = RESP.search(s) and (CONDITION.search(s) or SAME_DAY.search(s) or EXEMPT.search(s))
            if not ok:
                bad.append(s)
    return bad

def main(paths):
    failures = 0
    for p in paths:
        bad = check(p)
        if bad:
            failures += len(bad)
            print('FAIL', p)
            for s in bad:
                print('   ', s[:300])
        else:
            print('PASS', p)
    if failures:
        print('\nBLOCKED: %d sentence(s) put a one-leg sign under emergency response.' % failures)
        print('Fix the wording: one-leg sign alone = urgent same-day assessment;')
        print('only with sudden breathlessness / chest pain / fainting = emergency services.')
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
