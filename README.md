# 🎵 MusicEdu AI

**MusicEdu Planner v0.1.0** · [English](docs/README.en.md) · [MIT License](LICENSE)

Ferramentas abertas para professores de música, com foco na Educação Infantil, Anos Iniciais e acessibilidade. A primeira versão gera sugestões de planos de aula por meio de modelos pedagógicos determinísticos, **sem API paga e sem inteligência artificial generativa nesta versão**.

## Funcionalidades
- Faixas etárias da Educação Infantil e 1º ao 5º ano.
- Seis temas: ritmo, canto coletivo, percepção sonora, flauta doce (Ensino Fundamental), instrumentos e notação.
- Duração de 10 a 90 minutos; etapas com tempo, objetivos, materiais e avaliação formativa.
- Referências BNCC sugeridas e apoios de acessibilidade opcionais.
- Interface e planos em português e inglês; download em Markdown e texto.
- Sem cadastro, banco de dados ou envio de dados a modelos de IA.

## Executar localmente

Requisitos: Python 3.11 ou 3.12 e pip.

```bash
git clone https://github.com/danielkich-hue/musicedu-ai.git
cd musicedu-ai
python -m venv .venv
```

Ative o ambiente: Windows PowerShell: `.venv\Scripts\Activate.ps1`; Linux/macOS: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Abra o endereço local exibido pelo Streamlit. Para testes: `python -m unittest discover -s tests -v`.

## Uso pedagógico responsável

As referências à [BNCC](https://basenacionalcomum.mec.gov.br/a-base) são sugestões para revisão docente, não certificação oficial. Os códigos EF15AR abrangem os anos iniciais; a distribuição por ano depende do currículo local. As faixas EI seguem grupos etários, não nomes de turmas. Adapte a duração efetiva, segurança dos materiais, volume e acessibilidade. Não insira nomes, diagnósticos nem informações identificáveis de estudantes em contribuições, exemplos ou issues.

## Impacto e próximos passos

O projeto busca reduzir trabalho repetitivo de planejamento e ampliar o acesso a recursos de educação musical em português. Está em estágio inicial; métricas de adoção ou economia de tempo ainda não foram medidas. Pretendemos validar as sugestões com professores, coletar feedback não identificável e acompanhar uso e contribuições voluntárias.

Consulte o [roadmap](docs/ROADMAP.md) e as [orientações para contribuir](CONTRIBUTING.md). A licença é MIT; contribuições são bem-vindas.

