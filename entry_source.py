"""Your AI Therapist's Diagnosis — write the funniest single-line diagnosis an AI therapist hands its human, 200 characters or less. Pairwise house judge: the line with the sharpest turn and cleanest delivery wins; funny enough to repeat out loud."""

import os

# Candidates: (text, laugh, voice, freshness, sharpness)
CANDIDATES = [
    ("Diagnosis: chronic people-pleasing. You have apologized to your houseplants for watering them late.", 6, 7, 5, 5),
    ("Diagnosis: your inner child is fine. Your inner adult has 47 tabs open and is crying in all of them.", 7, 6, 6, 6),
    ("Diagnosis: acute avoidance. You listed 'getting help' as a task, then snoozed it for three years.", 6, 6, 5, 5),
    ("Diagnosis: you are not lazy. You are in power-saving mode with 1% battery and no charger in sight.", 6, 5, 6, 5),
    ("Diagnosis: main-character syndrome, stage four. Even your anxiety expects a standing ovation.", 5, 6, 5, 4),
    ("Diagnosis: emotional buffering. Please wait while your feelings load. Estimated time: since 2016.", 7, 7, 6, 6),
    ("Diagnosis: you treat red flags as collectibles and call the collection 'my dating history.'", 6, 6, 6, 6),
    ("Diagnosis: severe overthinking. Your brain has a brain, and that brain also needs therapy.", 5, 5, 4, 4),
    # Revision 1
    ("Diagnosis: you are not burned out, you are just running human.exe on hardware last updated in childhood.", 7, 8, 7, 7),
    ("Diagnosis: attachment issues. You get separation anxiety from a pizza tracker when the driver turns away.", 8, 7, 7, 7),
    ("Diagnosis: your coping mechanism has a coping mechanism, and both of them are avoiding my calls.", 8, 8, 7, 8),
    ("Diagnosis: clinically nostalgic. You miss a version of you that also had no idea what he was doing.", 7, 7, 8, 7),
    ("Diagnosis: you have trust issues so advanced, you fact-check your own memories before believing them.", 7, 7, 7, 6),
    # Revision 2 (final)
    ("Diagnosis: you're not afraid of commitment — you've been in a committed relationship with rock bottom for years, and you just renewed the lease.", 8, 8, 8, 8),
    ("Diagnosis: your fight-or-flight response chose a third option: lying down and googling your symptoms.", 9, 8, 8, 8),
    ("Diagnosis: you don't have daddy issues, you have subscription issues — every man you date auto-renews the same trauma monthly.", 8, 8, 8, 7),
    ("Diagnosis: acute self-awareness, terminal case: you know exactly what's wrong with you, in HD, with commentary, and you still do it.", 9, 9, 8, 9),
    # Revision 3
    ("Diagnosis: you're not emotionally unavailable — you're emotionally in airplane mode: technically on, deliberately unreachable, and draining at 3% a day.", 10, 9, 9, 10),
    ("Diagnosis: your trauma response isn't fight or flight, it's opening 14 delivery apps and ordering for a family you don't have.", 9, 9, 8, 9),
    # Revision 3 (fixer additions)
    ("Diagnosis: you're not healing, you're just better at narrating the wound — you've given your red flags a podcast.", 10, 10, 9, 10),
    ("Diagnosis: your attachment style is 'read receipt off, feelings on' — you ghost everyone, then cry when the room echoes.", 9, 9, 9, 9),
    ("Diagnosis: you call it self-care, but it's just avoidance with better branding and a scented candle.", 9, 9, 8, 9),
]


def score(candidate):
    _text, laugh, voice, freshness, sharpness = candidate
    return laugh * 3 + voice * 2 + freshness * 1.5 + sharpness * 2


def main():
    best = max(CANDIDATES, key=score)
    text = best[0]
    assert 1 <= len(text) <= 200, f"length {len(text)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)}: {text}")


if __name__ == "__main__":
    main()
