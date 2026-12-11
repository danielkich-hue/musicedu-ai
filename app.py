"""Streamlit interface for the MusicEdu Planner."""
import streamlit as st
from musicedu import __version__
from musicedu.planner import LEVELS, SUPPORTS, THEMES, generate_plan

st.set_page_config(page_title="MusicEdu AI · Planner", page_icon="🎵", layout="centered")
lang = st.sidebar.radio("Idioma / Language", ("pt", "en"), format_func=lambda x: {"pt": "Português", "en": "English"}[x])
pt = lang == "pt"
i = 0 if pt else 1
def tr(a, b):
    return a if pt else b

st.title("🎵 MusicEdu AI")
st.caption(f"MusicEdu Planner · v{__version__} · Open source")
st.write(tr("Planeje aulas de música acessíveis, da Educação Infantil ao 5º ano.",
            "Plan accessible music lessons, from early childhood to Grade 5."))
st.info(tr("Geração por modelos pedagógicos locais, sem API de IA. Revise as sugestões antes da aula.",
           "Local pedagogical templates, without an AI API. Review suggestions before teaching."))
st.sidebar.caption(tr("Não informe nomes, diagnósticos ou dados de estudantes.", "Do not enter student names, diagnoses or personal data."))
level = st.selectbox(tr("Faixa etária / turma", "Age group / grade"), list(LEVELS), index=5,
                     format_func=lambda x: LEVELS[x][i])
themes = [key for key in THEMES if not (level.startswith("ei") and key == "recorder")]
theme = st.selectbox(tr("Conteúdo musical", "Music topic"), themes,
                     format_func=lambda x: THEMES[x][lang][0])
duration = st.slider(tr("Duração (minutos)", "Duration (minutes)"), 10, 90, 35, 5)
support_labels = {"motor": ("Mobilidade / coordenação", "Mobility / coordination"),
                  "sensory": ("Sensibilidade sensorial", "Sensory accessibility"),
                  "attention": ("Atenção / organização", "Attention / organization"),
                  "communication": ("Comunicação alternativa", "Alternative communication")}
supports = st.multiselect(tr("Apoios de acessibilidade (opcional)", "Accessibility supports (optional)"),
                          list(SUPPORTS), format_func=lambda x: support_labels[x][i])
# Explicit generation keeps the exported plan identical to the preview.
params = (level, theme, duration, lang, tuple(supports))
if st.button(tr("Gerar planejamento", "Generate lesson plan"), type="primary", use_container_width=True):
    st.session_state["plan"] = generate_plan(*params)
    st.session_state["plan_params"] = params
if st.session_state.get("plan_params") == params:
    plan = st.session_state["plan"]
    st.divider()
    st.markdown(plan.to_markdown())
    st.download_button(tr("Baixar planejamento (.md)", "Download lesson plan (.md)"),
                       plan.to_markdown(), file_name="musicedu-plan.md", mime="text/markdown")
    st.download_button(tr("Baixar texto (.txt)", "Download text (.txt)"),
                       plan.to_markdown(), file_name="musicedu-plan.txt", mime="text/plain")
elif "plan" in st.session_state:
    st.caption(tr("Gere novamente para aplicar as alterações.", "Generate again to apply changes."))
st.divider()
st.caption(tr("Licença MIT · Projeto comunitário em desenvolvimento", "MIT license · Community project in development"))
