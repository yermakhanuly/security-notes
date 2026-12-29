"""Build ROADMAP.md and index.html from part1.txt, part2.txt, quiz.txt, terms.txt and template.html.

Run: python3 source/build.py (add --web for the GitHub Pages copy)
Line format: type|title|task|done when|links
Terms format: OSCP topic|term|plain meaning
Quiz format: week|question|answer|question|answer|interview question
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent
LABS = (HERE / "portswigger-labs.txt").read_text().split()
PS = "https://portswigger.net/web-security/"
TYPES = {"L": "Learn", "R": "Attack lab", "B": "Defend", "M": "Make"}
CD_FREE = set(
    "xlmrat tusk-infostealer reveal ramnit oski yellow-rat redline grabthephisher "
    "insider xworm phishstrike bluesky-ransomware openwire".split()
)
OST = {
    "Vulns1001_C-family+2023_v1": "OST2: C vulnerabilities",
    "Dbg1102_IntroGhidra+2024_v2": "OST2: Ghidra",
}
ATTACK = {
    "T1110/003": "Password spraying",
    "T1558/003": "Kerberoasting",
    "T1003": "Credential dumping",
    "T1021": "Remote services",
    "T1059": "Command interpreters",
}
TOKEN = re.compile(r"\s*(?:(pc|otw|pst|ps|ch|cd|gh|mt|ost|owasp):(\S+)|(.+?)=(https?://\S+))")

EXPERT = [
    ("Months 1-3", "Contribute", "Get five accepted contributions to public detection rules, security tools or documentation."),
    ("Months 1-6", "Go deep", "Spend 80% of your time on one specialty. Recreate and explain ten published pieces of work in it."),
    ("Months 4-9", "Do it for real", "Work real incidents, reviews or designs in a job. No lab replaces this."),
    ("Months 6-12", "Make something new", "Publish original work: a tool people use, a new detection method, or a responsibly reported flaw."),
    ("Year 2", "Teach", "Give a talk at a meetup or conference, and mentor one beginner."),
    ("Years 2-4", "Be trusted", "Lead a serious incident or a whole security design, and have experts ask for your opinion."),
]
NOTES = "https://github.com/gracenolan/Notes/blob/master/interview-study-notes-for-security-engineering.md"
PREP = [
    ("One-page CV", "Put your two strongest projects first. Each line says what you did and what changed.", "GitHub profile guide", "https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme"),
    ("Networking and web answers", "Answer five questions aloud, two minutes each. Record yourself once.", "Interview notes: networking", NOTES + "#networking"),
    ("Coding under time", "Solve one log-parsing problem in Python in 30 minutes, talking as you work.", "Interview notes: security coding", NOTES + "#security-themed-coding-challenges"),
    ("Three project stories", "For each project: the problem, what you did, the result, and what you would change.", "Interview notes: learning tips", NOTES + "#learning-tips"),
    ("Incident scenario", "Talk through a stolen account: check, contain, investigate, recover, tell people.", "Google SRE: incidents", "https://sre.google/workbook/incident-response/"),
    ("Mock interview", "Ask a friend to pick ten of the weekly interview questions and be strict.", "Interview notes: full list", NOTES),
]
THM = "https://tryhackme.com/room/"
HTB = "https://academy.hackthebox.com/course/preview/"
# Append only: ticks are saved as progress/oscp-<position>.
OSCP = [
    ("Linux privilege escalation", "Only one day in the main plan.", [("Lesson: Linux Privilege Escalation", HTB + "linux-privilege-escalation"), ("Linux Privilege Escalation room", THM + "linprivesc"), ("Linux PrivEsc", THM + "linuxprivesc"), ("Reference: ATT&CK privilege escalation", "https://attack.mitre.org/tactics/TA0004/")]),
    ("Windows privilege escalation", "Not in the main plan.", [("Lesson: Windows Privilege Escalation", HTB + "windows-privilege-escalation"), ("Windows PrivEsc", THM + "windows10privesc")]),
    ("Password attacks", "Theory only in the main plan.", [("Lesson: Password Attacks", HTB + "password-attacks"), ("Crack the Hash", THM + "crackthehash"), ("Hydra", THM + "hydra"), ("Reference: ATT&CK brute force", "https://attack.mitre.org/techniques/T1110/")]),
    ("Active Directory", "Covers three syllabus topics: enumeration, authentication and lateral movement.", [("Lesson: Active Directory Enumeration and Attacks", HTB + "active-directory-enumeration--attacks"), ("Attacktive Directory", THM + "attacktivedirectory"), ("Lesson: TCM free video courses", "https://academy.tcm-sec.com/p/learn-penetration-testing-free"), ("Reference: ATT&CK Kerberos tickets", "https://attack.mitre.org/techniques/T1558/"), ("Reference: ATT&CK lateral movement", "https://attack.mitre.org/tactics/TA0008/"), ("Reference: OffSec AD exam preparation", "https://help.offsec.com/hc/en-us/articles/4547917816468-OffSec-OSCP-Exam-with-AD-Preparation")]),
    ("Tunnelling and pivoting", "Not in the main plan. Not confirmed that the Wreath room is still free.", [("Lesson: Pivoting, Tunneling and Port Forwarding", HTB + "pivoting-tunneling-and-port-forwarding"), ("Wreath", THM + "wreath"), ("Reference: ATT&CK tunnelling", "https://attack.mitre.org/techniques/T1572/"), ("Reference: ATT&CK proxy", "https://attack.mitre.org/techniques/T1090/")]),
    ("Information gathering", "The main plan only scans your own machine.", [("Lesson: Network Enumeration with Nmap", HTB + "network-enumeration-with-nmap"), ("Lesson: Footprinting", HTB + "footprinting"), ("Passive Recon", THM + "passiverecon"), ("Active Recon", THM + "activerecon"), ("Nmap", THM + "nmap01"), ("Reference: Nmap book", "https://nmap.org/book/toc.html")]),
    ("Vulnerability scanning", "The main plan only scans a container image.", [("Lesson: Vulnerability Assessment", HTB + "vulnerability-assessment"), ("OpenVAS", THM + "openvas"), ("Reference: National Vulnerability Database", "https://nvd.nist.gov/vuln")]),
    ("The Metasploit Framework", "In the exam you may use it on one target only.", [("Lesson: Using the Metasploit Framework", HTB + "using-the-metasploit-framework"), ("Lesson: Metasploit Unleashed", "https://www.offsec.com/metasploit-unleashed/"), ("Reference: Metasploit documentation", "https://docs.metasploit.com/")]),
    ("Practice machines", "The most important practice for the exam. Proving Grounds Play is free for 3 hours a day but Linux only, so use another platform for Windows.", [("Proving Grounds Play", "https://www.offsec.com/labs/play/"), ("Hack The Box Starting Point", "https://app.hackthebox.com/starting-point"), ("Reference: LainKusanagi OSCP-like machine list", "https://docs.google.com/spreadsheets/d/18weuz_Eeynr6sXFQ87Cd5F0slOj9Z6rt/"), ("Reference: TJ Null machine list", "https://docs.google.com/spreadsheets/d/1dwSMIAPIam0PuRBkCiDI88pU3yzrqqHkDtBngUHNCw8/"), ("Reference: IppSec video search", "https://ippsec.rocks/")]),
    ("Client-side attacks", "No good free or student-plan course found. The full practice is in OffSec's paid PEN-200 course, so learn the idea and the defences here.", [("Reference: ATT&CK malicious attachments", "https://attack.mitre.org/techniques/T1566/001/"), ("Reference: ATT&CK user execution", "https://attack.mitre.org/techniques/T1204/"), ("Reference: PEN-200 syllabus", "https://manage.offsec.com/app/uploads/2026/03/PEN-200_Syllabus.pdf")]),
    ("Exam rules and scoring", "Since 1 December 2026 you need 400 on a 100 to 500 scale, not 70 points.", [("Reference: Exam guide", "https://help.offsec.com/hc/en-us/articles/360040165632"), ("Reference: Scoring FAQ", "https://help.offsec.com/hc/en-us/articles/54589877508884-OSCP-Equated-Scaled-Scoring-FAQ"), ("Reference: Exam FAQ", "https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ"), ("Reference: Official topic list", "https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge")]),
    ("Known applications", "Practise recognising common software and its known weaknesses.", [("Lesson: Attacking Common Applications", HTB + "attacking-common-applications")]),
    ("Exam-style reports", "Weak documentation can cost all the points for a machine.", [("Lesson: Documentation and Reporting", HTB + "documentation--reporting"), ("Reference: Public penetration-testing reports", "https://github.com/juliocesarfort/public-pentesting-reports")]),
    ("Antivirus evasion", "The student plan covers HTB modules up to Tier II. This lesson is reported to be Tier III, so check its price before you count on it. OffSec's paid PEN-200 course also covers this.", [("Lesson: Introduction to Windows Evasion Techniques", HTB + "introduction-to-windows-evasion-techniques"), ("Reference: ATT&CK obfuscated files", "https://attack.mitre.org/techniques/T1027/"), ("Reference: Microsoft Defender Antivirus", "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows")]),
    ("Public exploits", "Find published exploit code, judge it, and adapt it to a lab.", [("Lesson: Getting Started, public exploits section", HTB + "getting-started"), ("Lesson: Stack-Based Buffer Overflows on Linux", HTB + "stack-based-buffer-overflows-on-linux-x86"), ("Reference: SearchSploit manual", "https://www.exploit-db.com/searchsploit"), ("Reference: Exploit Database", "https://www.exploit-db.com/")]),
    ("Mock exams", "Use machines you have never seen. Book the real exam only when every check below is true.", [("OffSec Proving Grounds Practice (paid)", "https://www.offsec.com/labs/practice/"), ("Reference: Exam guide", "https://help.offsec.com/hc/en-us/articles/360040165632")]),
    ("Cloud attacks", "An extra. The PEN-200 course teaches AWS, but it is not on OffSec's published OSCP+ topic list. Do it last.", [("flAWS challenge", "http://flaws.cloud/"), ("Reference: PEN-200 overview", "https://www.offsec.com/courses/pen-200/")]),
]
# Rough guide, 60 to 90 minutes a day. An estimate, not a figure from the course providers.
WEEKS = {0: 2, 1: 2, 2: 2, 3: 4, 4: 2, 5: 2, 6: 1, 7: 1, 8: 8, 9: 1, 10: 0, 11: 2, 12: 1, 13: 1, 14: 2, 15: 3, 16: 1}
TERMS = {}
for _line in (HERE / "terms.txt").read_text().splitlines():
    _topic, _term, _meaning = _line.split("|")
    TERMS.setdefault(_topic, []).append((_term, _meaning))
if set(TERMS) != {x[0] for x in OSCP}:
    raise SystemExit(f"Terms and OSCP topics differ: {set(TERMS) ^ {x[0] for x in OSCP}}")
# Practice tasks: id|OSCP position|type|title|task|done when|links. Ticks are saved as progress/<id>, so never change an id.
PRACTICE = {}
def load_practice():
    seen = set()
    for line in (HERE / "sessions.txt").read_text().splitlines():
        key, topic, kind, title, task, done, src = line.split("|")
        if key in seen or not re.fullmatch(r"(session|machine|ready)-\d+", key):
            raise SystemExit(f"Bad or repeated practice id: {key}")
        seen.add(key)
        used = {u for _, u in OSCP[int(topic)][2]}
        extra = {u: (a, u) for a, u in links(src) if u not in used}
        PRACTICE.setdefault(int(topic), []).append((key, kind, title, task, done, list(extra.values())))
OSCP = [(*x, TERMS[x[0]]) for x in OSCP]
# Display order only. Numbers are positions in OSCP, so saved ticks never move.
STEPS = [
    ("Finding weak points", "Work out what a target runs and where it is weak. Take notes properly from the start.", [12, 5, 6, 14, 11]),
    ("One machine", "Go from a normal user to full control of one machine.", [2, 0, 1, 9, 13, 7]),
    ("A whole network", "Move between machines and understand a Windows domain.", [3, 4]),
    ("Exam preparation", "Know the rules, practise alone and write it up.", [10, 8, 15, 16]),
]
# The one path through everything: P is a phase, S is an OSCP step.
PATH = [
    ("Beginner", "Learn how computers, networks and websites work, and how websites break.", ["P0", "P1"]),
    ("Intermediate", "Look inside systems and company networks, then start hands-on penetration testing.", ["P2", "P3", "S0", "S1"]),
    ("Advanced", "Test whole networks, catch attackers, secure the cloud and find new kinds of flaws.", ["S2", "P4", "P5", "P6"]),
    ("Expert", "Bring everything together alone, then get ready for the OSCP exam.", ["P7", "S3"]),
]
if sorted(i for s in STEPS for i in s[2]) != list(range(len(OSCP))):
    raise SystemExit("Every OSCP topic must be in exactly one step")
if sorted(x for p in PATH for x in p[2]) != [f"P{i}" for i in range(8)] + [f"S{i}" for i in range(len(STEPS))]:
    raise SystemExit("PATH must use every phase and step once")

OSCP_NOTE = "OSCP topics are extra to the 390 days, so take as long as you need. The weeks shown are rough estimates. Most of their lessons are Hack The Box Academy modules, which need the paid [student plan](https://help.hackthebox.com/en/articles/13465244-getting-the-student-subscription). Subscribe after phase 4, when you reach the first OSCP topic. The exam itself is also paid."


def pace(i):
    return f" About {WEEKS[i]} week{'s' if WEEKS[i] > 1 else ''}." if WEEKS[i] else ""


def grouped(items):
    """Split links into lessons, practice and references by their label prefix."""
    out = {"Lessons": [], "Practice": [], "References": []}
    for name, url in items:
        kind, _, rest = name.partition(": ")
        key = {"Lesson": "Lessons", "Reference": "References"}.get(kind)
        out[key or "Practice"].append((rest if key else name, url))
    return [(k, v) for k, v in out.items() if v]


WEEKEND = {
    0: ("Play two levels of OverTheWire Krypton", "https://overthewire.org/wargames/krypton/"),
    1: ("Solve one Juice Shop challenge", "https://pwning.owasp-juice.shop/"),
    2: ("Solve one Cryptopals or CryptoHack challenge", "https://cryptohack.org/challenges/"),
    3: ("Read one DFIR Report article and map it to ATT&CK", "https://thedfirreport.com/"),
    4: ("Play a KC7 daily game or a short case", "https://kc7cyber.com/modules"),
    5: ("Try one lab from the cloud labs list", "https://github.com/iknowjason/Awesome-CloudSec-Labs"),
    6: ("Join a weekend CTF for two hours", "https://ctftime.org/"),
    7: ("Rest, or polish your capstone", "https://ctftime.org/"),
}


def words(slug):
    return slug.replace("-", " ").replace("_", " ")


def lab(slug):
    want = slug if "lab-" in slug else "lab-" + slug
    if "/" in slug and "lab-" not in slug:
        head, tail = slug.rsplit("/", 1)
        want = f"{head}/lab-{tail}"
    hits = [x for x in LABS if x == want or x.endswith("/" + want)]
    if len(hits) != 1:
        raise SystemExit(f"Lab {slug!r} matched {len(hits)}: {hits}")
    return hits[0]


def link(kind, slug):
    if kind == "pc":
        return f"pwn.college: {words(slug.split('/')[-1])}", f"https://pwn.college/{slug}/"
    if kind == "otw":
        return f"Bandit level {slug[13:]}", f"https://overthewire.org/wargames/{slug}.html"
    if kind == "pst":
        return f"Topic: {words(slug.split('/')[-1])}", PS + slug
    if kind == "ps":
        path = lab(slug)
        return f"Lab: {words(path.split('lab-')[-1])}", PS + path
    if kind == "ch":
        return f"CryptoHack: {words(slug)}", f"https://cryptohack.org/challenges/{slug}/"
    if kind == "cd":
        if slug not in CD_FREE:
            raise SystemExit(f"Not a verified free lab: {slug}")
        return f"CyberDefenders: {words(slug)}", f"https://cyberdefenders.org/blueteam-ctf-challenges/{slug}/"
    if kind == "gh":
        return f"GitHub: {slug.split('/')[1]}", f"https://github.com/{slug}"
    if kind == "mt":
        return f"ATT&CK: {ATTACK[slug]}", f"https://attack.mitre.org/techniques/{slug}/"
    if kind == "ost":
        return OST[slug], f"https://p.ost2.fyi/courses/course-v1:OpenSecurityTraining2+{slug}/about"
    return f"OWASP: {words(slug)}", f"https://cheatsheetseries.owasp.org/cheatsheets/{slug}_Cheat_Sheet.html"


def links(text):
    out, pos = [], 0
    while pos < len(text.rstrip()):
        m = TOKEN.match(text, pos)
        if not m:
            raise SystemExit(f"Bad links: {text[pos:]!r}")
        out.append(link(m[1], m[2]) if m[1] else (m[3].strip(), m[4]))
        pos = m.end()
    return out


def load():
    phases, n = [], 0
    for part in ("part1.txt", "part2.txt"):
        for line in (HERE / part).read_text().splitlines():
            if not line.strip():
                continue
            if line.startswith("## "):
                phases[-1]["weeks"].append({"t": line[3:], "days": []})
            elif line.startswith("# "):
                t, about, finish = (x.strip() for x in line[2:].split("|"))
                phases.append({"t": t, "about": about, "finish": finish, "weeks": []})
            else:
                f = line.split("|")
                # "||" can appear inside a task (shell operator)
                kind, title, done, src = f[0], f[1], f[-2], f[-1]
                task = "|".join(f[2:-2])
                n += 1
                phases[-1]["weeks"][-1]["days"].append(
                    {"n": n, "k": kind, "t": title, "do": task, "done": done, "l": links(src)}
                )
    quiz = [x.split("|")[1:] for x in (HERE / "quiz.txt").read_text().splitlines() if x]
    weeks = [w for p in phases for w in p["weeks"]]
    if len(quiz) != len(weeks):
        raise SystemExit(f"{len(quiz)} quizzes for {len(weeks)} weeks")
    for w, q in zip(weeks, quiz):
        w["q"] = q
    for i, p in enumerate(phases):
        p["weekend"] = WEEKEND[i]
        for w in p["weeks"]:
            if len(w["days"]) != 5:
                raise SystemExit(f"{w['t']} has {len(w['days'])} days")
    return phases, n


def markdown(phases, total):
    o = [
        "# Security engineer roadmap", "",
        f"{total} study days, 5 a week, 60 to 90 minutes each. Days are numbered, not dated: if you miss one, just continue.", "",
        "**Legal rule:** practise only on these labs, your own systems, or systems you have written permission to test.", "",
    ]
    names = {f"P{i}": f"Phase {i + 1}: {p['t']}" for i, p in enumerate(phases)} | {f"S{i}": f"OSCP: {s[0]}" for i, s in enumerate(STEPS)}
    o += ["## Contents", ""] + [f"{i}. **{t}:** " + ", ".join(names[x] for x in ids) for i, (t, _, ids) in enumerate(PATH, 1)]
    o += ["", "Then: interview prep and the expert track.", "", OSCP_NOTE, ""]
    blocks = {}
    wk = 0
    top = o
    for i, p in enumerate(phases, 1):
        o = blocks[f"P{i - 1}"] = [f"### Phase {i}: {p['t']}", "", f"{p['about']}.", "", f"**You finish with:** {p['finish']}.", "",
              f"**Optional weekend challenge:** [{p['weekend'][0]}]({p['weekend'][1]})", ""]
        for w in p["weeks"]:
            wk += 1
            o += [f"#### Week {wk}: {w['t']}", ""]
            for d in w["days"]:
                o += [f"- [ ] **Day {d['n']}: {d['t']}** ({TYPES[d['k']]})", f"  - Do: {d['do']}",
                      f"  - Done when: {d['done']}",
                      "  - Links: " + ", ".join(f"[{a}]({b})" for a, b in d["l"])]
            q = w["q"]
            o += [f"- **Week {wk} quiz**", f"  1. {q[0]} *Answer: {q[1]}*", f"  2. {q[2]} *Answer: {q[3]}*",
                  f"  - Say aloud, as in an interview: {q[4]}", ""]
    for n, (title, about, ids) in enumerate(STEPS):
        o = blocks[f"S{n}"] = [f"### OSCP: {title}", "", about, ""]
        for i in ids:
            a, b, l, terms = OSCP[i]
            o += [f"- [ ] **{a}.** {b}{pace(i)}"]
            o += [f"  - {k}: " + ", ".join(f"[{c}]({u})" for c, u in v) for k, v in grouped(l)]
            o += ["  - Terms:"] + [f"    - **{t}:** {m}" for t, m in terms]
            for _, kind, title, task, done, extra in PRACTICE.get(i, []):
                o += [f"  - [ ] {title}" if kind == "C" else f"  - [ ] **{title}** ({TYPES[kind]})"]
                if task:
                    o += [f"    - Do: {task}", f"    - Done when: {done}"]
                if extra:
                    o += ["    - Links: " + ", ".join(f"[{c}]({u})" for c, u in extra)]
        o += [""]
    o = top
    for i, (title, about, ids) in enumerate(PATH, 1):
        o += [f"## Level {i}: {title}", "", about, ""]
        for x in ids:
            o += blocks[x]
    o += ["## Interview prep: use it any time after week 9", ""]
    o += [f"- [ ] **{a}.** {b} [{c}]({u})" for a, b, c, u in PREP] + [""]
    o += ["## Expert track: after day 390", ""]
    o += [f"- [ ] **{a}: {b}.** {c}" for a, b, c in EXPERT]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    phases, total = load()
    load_practice()
    (OUT / "ROADMAP.md").write_text(markdown(phases, total))
    data = json.dumps({"phases": phases, "expert": EXPERT, "prep": PREP, "path": PATH, "steps": [(t, b, [(i, OSCP[i][0], OSCP[i][1] + pace(i), grouped(OSCP[i][2]), OSCP[i][3], PRACTICE.get(i, [])) for i in ids]) for t, b, ids in STEPS]}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = (HERE / "template.html").read_text().replace("__DATA__", data)
    if "--web" in sys.argv:  # GitHub Pages copy: progress is kept in the browser
        for old, new in (("</head>", (HERE / "web.html").read_text() + "</head>"), ("say('Progress saves automatically')", "say('Progress saves in this browser only')")):
            if page.count(old) != 1:
                raise SystemExit(f"Expected one {old!r}")
            page = page.replace(old, new)
        page = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="description" content="A 390-day security engineering roadmap with OSCP practice, quizzes and progress tracking.">', page)
    (OUT / "index.html").write_text(page)
    urls = sorted({u for p in phases for w in p["weeks"] for d in w["days"] for _, u in d["l"]} | {p["weekend"][1] for p in phases} | {x[3] for x in PREP} | {u for x in OSCP for _, u in x[2]} | {u for v in PRACTICE.values() for x in v for _, u in x[5]})
    (HERE / "links.txt").write_text("\n".join(urls) + "\n")
    print(total, "days,", sum(len(p["weeks"]) for p in phases), "weeks,", len(urls), "links,", len(OSCP), "OSCP topics,", sum(map(len, PRACTICE.values())), "practice tasks")
