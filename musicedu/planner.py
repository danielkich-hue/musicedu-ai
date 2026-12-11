"""Deterministic bilingual lesson planning, with no external services."""
from dataclasses import dataclass
from typing import Tuple

# Each localized theme contains title, objective, resources, exploration, practice, assessment.
THEMES = {
    "rhythm": {
        "pt": ("Ritmo e percussão corporal", "Reproduzir e criar padrões rítmicos mantendo a pulsação.", "Corpo, cartões de pulsação", "Marque uma pulsação com palmas; alterne sons e pausas.", "Faça jogos de eco e crie sequências de quatro pulsações em duplas.", "Observe a pulsação e a reprodução ou criação de padrões."),
        "en": ("Rhythm and body percussion", "Repeat and create rhythmic patterns while keeping a steady beat.", "Body, beat cards", "Clap a steady beat and alternate sounds and rests.", "Play echo games and create four-beat sequences in pairs.", "Observe steady beat and pattern imitation or creation."),
        "codes": ("EF15AR14", "EF15AR15", "EF15AR17"),
    },
    "voice": {
        "pt": ("Canto coletivo", "Explorar a voz com conforto e participar de frases cantadas.", "Canção conhecida ou autoral, cartões de imagens", "Explore vocalizações suaves em região confortável e escute uma frase.", "Cante frases curtas em eco, alternando solista e grupo; invente uma resposta.", "Observe escuta, participação e resposta às frases sem exigir afinação perfeita."),
        "en": ("Group singing", "Explore the voice comfortably and participate in sung phrases.", "Familiar or original song, picture cards", "Explore gentle vocal sounds in a comfortable range and listen to a phrase.", "Echo short sung phrases, alternate solo and group, and invent a response.", "Observe listening, participation and phrase response without demanding perfect pitch."),
        "codes": ("EF15AR14", "EF15AR17"),
    },
    "listening": {
        "pt": ("Percepção sonora", "Distinguir e comparar características dos sons.", "Objetos sonoros seguros, cartões de contraste", "Apresente pares de sons contrastantes em volume confortável.", "Organize jogos de identificação de timbre, duração e intensidade; represente as escolhas.", "Observe a diferenciação de pelo menos um contraste por gesto, fala ou cartão."),
        "en": ("Sound perception", "Distinguish and compare sound qualities.", "Safe sound-making objects, contrast cards", "Present pairs of contrasting sounds at a comfortable volume.", "Play timbre, duration and loudness identification games; represent choices.", "Observe recognition of at least one contrast through gesture, speech or cards."),
        "codes": ("EF15AR14", "EF15AR15"),
    },
    "recorder": {
        "pt": ("Flauta doce", "Explorar emissão suave, postura e coordenação de dedilhado.", "Flautas individuais higienizadas, cartões de dedilhado", "Modele postura, respiração natural e emissão suave de uma nota.", "Pratique respostas com uma ou duas notas conhecidas, intercalando pausas e escuta.", "Observe postura confortável, emissão e resposta rítmica, sem forçar o sopro."),
        "en": ("Recorder", "Explore gentle tone production, posture and fingering coordination.", "Individual clean recorders, fingering cards", "Model posture, natural breathing and a gentle single note.", "Practice responses with one or two familiar notes, alternating rests and listening.", "Observe comfortable posture, tone and rhythmic response without forcing breath."),
        "codes": ("EF15AR14", "EF15AR15"),
    },
    "instruments": {
        "pt": ("Instrumentos e timbres", "Explorar fontes sonoras e comparar timbres.", "Instrumentos disponíveis ou objetos seguros", "Demonstre como produzir sons de formas diferentes.", "Faça rodízio de estações e crie um acompanhamento com duas fontes sonoras.", "Observe escolhas de timbre, cuidado com materiais e participação coletiva."),
        "en": ("Instruments and timbre", "Explore sound sources and compare timbres.", "Available instruments or safe objects", "Demonstrate different ways of producing sound.", "Rotate through stations and create an accompaniment with two sound sources.", "Observe timbre choices, care for materials and group participation."),
        "codes": ("EF15AR15", "EF15AR17"),
    },
    "notation": {
        "pt": ("Notação musical", "Relacionar sons e silêncios a representações gráficas.", "Papel, lápis, cartões de símbolos", "Associe marcas simples a sons curtos, longos e pausas.", "Crie uma partitura gráfica e execute a sequência de um colega.", "Observe a correspondência entre símbolos e eventos sonoros."),
        "en": ("Music notation", "Connect sounds and rests to graphic representations.", "Paper, pencils, symbol cards", "Match simple marks with short sounds, long sounds and rests.", "Create a graphic score and perform a peer's sequence.", "Observe correspondence between symbols and sound events."),
        "codes": ("EF15AR16", "EF15AR14"),
    },
}

# Explicit age bands avoid assuming that school class names match BNCC age groups.
LEVELS = {
    "ei01": ("Bebês (0–18 meses)", "Babies (0–18 months)"),
    "ei02": ("Crianças bem pequenas (19 meses–3 anos)", "Toddlers (19 months–3 years)"),
    "ei03": ("Crianças pequenas (4–5 anos)", "Preschool (4–5 years)"),
    **{f"ef{i}": (f"{i}º ano", f"Grade {i}") for i in range(1, 6)},
}
SUPPORTS = {
    "motor": ("Ofereça instrumentos apoiados, gestos pequenos, escolha por olhar ou parceiro; não exija movimento amplo.", "Offer supported instruments, small gestures, eye-gaze choices or a partner; avoid requiring large movements."),
    "sensory": ("Antecipe sons, mantenha volume confortável, permita pausas e ofereça sinais visuais ou vibração segura.", "Preview sounds, keep volume comfortable, allow breaks and offer visual cues or safe vibration."),
    "attention": ("Use instruções de uma etapa, rotina visual, turnos curtos e pausas de movimento.", "Use one-step directions, a visual routine, short turns and movement breaks."),
    "communication": ("Aceite apontar, gestos, imagens ou comunicação alternativa em vez de resposta oral.", "Accept pointing, gestures, pictures or alternative communication instead of spoken answers."),
}
TEXT = {
    "pt": {
        "steps": ("Acolhimento", "Exploração", "Prática musical", "Síntese"),
        "warm": "Apresente a rotina com um sinal musical de início e convide a turma a participar sem obrigatoriedade.",
        "close": "Retome a experiência, ofereça escolhas de resposta e encerre com um sinal musical.",
        "baby": "Faça interações breves com adulto próximo, sons suaves e objetos grandes, seguros e supervisionados; respeite sinais de cansaço.",
        "toddler": "Use uma instrução de cada vez, imitação e ciclos curtos com movimento livre.",
        "preschool": "Use histórias, imagens e jogos de imitação, com espaço para escolhas.",
        "early": "Modele antes da prática e use sequências curtas; repita com apoio visual.",
        "later": "Amplie a autonomia: combine criação em pequenos grupos, revisão e apresentação opcional.",
        "universal": "Ofereça diferentes formas de participação; ajuste volume, tempo e materiais às necessidades da turma.",
        "labels": ("Objetivo", "Referências BNCC sugeridas", "Materiais", "Sequência", "Avaliação formativa", "Acessibilidade", "Adequação à faixa etária"),
        "notice": "Sugestão pedagógica, não validação oficial. Revise conforme o currículo local e a realidade da turma.",
        "minutes": "min",
    },
    "en": {
        "steps": ("Welcome", "Exploration", "Music practice", "Reflection"),
        "warm": "Introduce the routine with a musical start cue and invite participation without pressure.",
        "close": "Review the experience, offer response choices and finish with a musical cue.",
        "baby": "Use brief interactions with an adult nearby, gentle sounds and large, safe, supervised objects; respect signs of fatigue.",
        "toddler": "Use one instruction at a time, imitation and short cycles with free movement.",
        "preschool": "Use stories, pictures and imitation games with opportunities for choice.",
        "early": "Model before practice and use short sequences; repeat with visual support.",
        "later": "Increase autonomy through small-group creation, revision and optional sharing.",
        "universal": "Offer different ways to participate; adapt volume, timing and materials to the group.",
        "labels": ("Objective", "Suggested BNCC references", "Materials", "Lesson sequence", "Formative assessment", "Accessibility", "Age adaptation"),
        "notice": "Pedagogical suggestion, not official validation. Review against the local curriculum and classroom context.",
        "minutes": "min",
    },
}


@dataclass(frozen=True)
class Step:
    title: str
    minutes: int
    activity: str


@dataclass(frozen=True)
class Plan:
    title: str
    level: str
    duration: int
    objective: str
    codes: Tuple[str, ...]
    materials: str
    steps: Tuple[Step, ...]
    assessment: str
    accessibility: Tuple[str, ...]
    adaptation: str
    language: str

    def to_markdown(self) -> str:
        t = TEXT[self.language]
        a, b, c, d, e, f, g = t["labels"]
        lines = [f"# {self.title}", f"{self.level} · {self.duration} min", "",
                 f"## {a}", self.objective, "", f"## {b}", ", ".join(self.codes),
                 "", f"## {c}", self.materials, "", f"## {d}"]
        lines += [f"- **{s.title} ({s.minutes} min):** {s.activity}" for s in self.steps]
        lines += ["", f"## {e}", self.assessment, "", f"## {f}"]
        lines += [f"- {item}" for item in self.accessibility]
        lines += ["", f"## {g}", self.adaptation, "", t["notice"],
                  "", "BNCC: https://basenacionalcomum.mec.gov.br/a-base"]
        return "\n".join(lines)


def generate_plan(level: str, theme: str, duration: int, language: str = "pt",
                  supports: Tuple[str, ...] = ()) -> Plan:
    """Build a lesson from curated templates. Duration is 10–90 whole minutes."""
    if level not in LEVELS or theme not in THEMES or language not in TEXT:
        raise ValueError("Unknown level, theme or language")
    if type(duration) is not int or not 10 <= duration <= 90:
        raise ValueError("Duration must be an integer from 10 to 90")
    if any(s not in SUPPORTS for s in supports):
        raise ValueError("Unknown accessibility support")
    if level.startswith("ei") and theme == "recorder":
        raise ValueError("Recorder playing is reserved for elementary grades")
    t = TEXT[language]
    i = 0 if language == "pt" else 1
    title, objective, materials, explore, practice, assess = THEMES[theme][language]
    codes = THEMES[theme]["codes"]
    age_key = "early" if level in ("ef1", "ef2") else "later"
    if level.startswith("ei"):
        age_key = {"ei01": "baby", "ei02": "toddler", "ei03": "preschool"}[level]
        codes = {"ei01": ("EI01TS01",), "ei02": ("EI02TS01",), "ei03": ("EI03TS01", "EI03TS03")}[level]
        if level == "ei01":
            objective = ("Explorar sons e responder livremente a estímulos musicais suaves." if i == 0 else
                         "Explore sounds and respond freely to gentle musical stimuli.")
            materials = ("Voz do adulto e objetos sonoros grandes e seguros." if i == 0 else
                         "Adult voice and large, safe sound-making objects.")
            explore = ("O adulto produz sons suaves, alternando som e silêncio, e observa as reações." if i == 0 else
                       "The adult makes gentle sounds, alternating sound and silence, and observes responses.")
            practice = ("Repita sons escolhidos a partir das reações da criança; permita exploração supervisionada." if i == 0 else
                        "Repeat sounds guided by the child's responses; allow supervised exploration.")
            assess = ("Observe interesse, olhar, movimentos ou vocalizações espontâneas." if i == 0 else
                      "Observe interest, gaze, movement or spontaneous vocalizations.")
        elif level == "ei02" and theme == "notation":
            objective = ("Associar um gesto ou uma imagem simples a um som." if i == 0 else "Associate a gesture or simple picture with a sound.")
            practice = ("Use cartões grandes e alterne som e silêncio em jogos de imitação." if i == 0 else "Use large cards and alternate sound and silence in imitation games.")
    times = [duration * 15 // 100, duration * 25 // 100, duration * 45 // 100]
    times.append(duration - sum(times))
    activities = (t["warm"], explore, practice, t["close"])
    steps = tuple(Step(n, m, a) for n, m, a in zip(t["steps"], times, activities))
    access = (t["universal"],) + tuple(SUPPORTS[s][i] for s in dict.fromkeys(supports))
    return Plan(title, LEVELS[level][i], duration, objective, codes, materials, steps,
                assess, access, t[age_key], language)
