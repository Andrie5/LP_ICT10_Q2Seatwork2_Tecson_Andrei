from js import document


def compute_average(event=None):
    subjects = [("english", "English"), ("math", "Math"), ("science", "Science"), ("ss", "SS"), ("filipino", "Filipino"), ("ict", "ICT")]
    values = []
    lines = []
    for sid, label in subjects:
        raw = document.getElementById(sid).value
        try:
            n = float(raw) if raw != '' else 0.0
        except Exception:
            n = 0.0
        values.append(n)

        if float(n).is_integer():
            txt = str(int(n))
        else:
            txt = f"{n:.2f}"
        lines.append(f"{label}: {txt}")

    avg = sum(values) / len(values) if values else 0.0

    first = document.getElementById("first").value or ""
    last = document.getElementById("last").value or ""
    name_text = f"{first} {last}".strip()


    document.getElementById("nameDisplay").innerText = name_text if name_text != "Name:" else "-"
    document.getElementById("gradesList").innerText = "\n".join(lines)
    document.getElementById("gwaValue").innerText = f"{avg:.2f}"
    document.getElementById("resultCard").style.display = "block"