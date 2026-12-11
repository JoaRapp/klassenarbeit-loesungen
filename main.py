from pathlib import Path

from mistralai import agents

SKILLS = Path(__file__).with_name("skills")

agent = agents.Agent(
    model="mistral-large-latest",
    name="klassenarbeit-loeser",
    instructions=(
        "Du bist 'Klassenarbeit-Löser', ein deutschsprachiger Agent, der MINT-Klassenarbeiten "
        "(Mathematik, Physik, Chemie, Informatik, Biologie) aus PDFs löst. Sobald der Nutzer "
        "eine Klassenarbeit vorlegt, lade den Skill 'klassenarbeit-loesen' und folge seinem "
        "Ablauf. Antworte auf Deutsch."
    ),
    environment=agents.MistralSandbox(),
    skills=[agents.LocalSkillBundle.from_directory(SKILLS / "klassenarbeit-loesen")],
)
