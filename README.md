[README.md](https://github.com/user-attachments/files/35558605/README.md)
# Análise dos Cursos de Tecnologia da UNIP: Presencial x EAD

[![Universidade Presbiteriana Mackenzie](https://img.shields.io/badge/Mackenzie-FCI-red.svg)](https://www.mackenzie.br/)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Concluído%20(Etapa%204)-success.svg)]()
[![ODS 4](https://img.shields.io/badge/ODS-4%20Educação%20de%20Qualidade-green.svg)](https://brasil.un.org/pt-br/sdgs/4)

Projeto da disciplina **Projeto I**, do curso de Tecnologia em Banco de Dados da **Universidade Presbiteriana Mackenzie** (Faculdade de Computação e Informática - FCI).

---

## 📺 Vídeo da Apresentação Final (Etapa 4)

Assista à apresentação final completa com storytelling em 4 minutos e 55 segundos:

▶️ **[Assistir no YouTube: Análise dos Cursos de Tecnologia da UNIP: Presencial vs EAD](https://www.youtube.com/watch?v=Lzhyr2ElFwU)**

📄 **Documento final (Etapas 1 a 4):** [`docs/A4_Projeto_Aplicado_Documento_Final.pdf`](docs/A4_Projeto_Aplicado_Documento_Final.pdf)

---

## 🎯 Objetivo

Analisar e comparar os cursos de graduação da área de Computação e Tecnologias da Informação e Comunicação (TIC) da **Universidade Paulista (UNIP)** nas modalidades **presencial** e **EAD**, considerando oferta, distribuição geográfica e fluxo de estudantes (ingressantes, matrículas e concluintes), a partir dos **Microdados do Censo da Educação Superior 2024** (Inep).

---

## 🗂️ Base de dados

- **Fonte:** [Microdados do Censo da Educação Superior 2024](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados), do Inep (arquivo `MICRODADOS_CADASTRO_CURSOS_2024.CSV`, 720.349 registros).
- **Recorte:** UNIP (código da instituição 322) e área de Computação e TIC, com **1.651 registros**, **7 cursos**, **493 municípios** (contados pelo nome e pela UF) e as **27 unidades federativas**.
- **Unidade de análise:** cada registro é uma **oferta**, ou seja, um curso oferecido em um município. Uma oferta não é um polo físico.
- O significado de cada variável está em [`data/dicionario_dados.md`](data/dicionario_dados.md).

---

## 👥 Integrantes (Grupo 6)

| Nome | RA | E-mail |
|---|---|---|
| Barbara Angélica Viana Moreira | 10754628 | barbara.29avm@gmail.com |
| Felipe Oliveira Rodrigues | 10781797 | felipeorodrigues3@gmail.com |
| Rusivel Samuel Vieira de Farias | 10776024 | rusivelf@gmail.com |
| Thiago Costa Ribeiro Moura Martins | 10773524 | thcosta.dados@outlook.com |

---

## 🔍 Principais Achados da Pesquisa

| Achado | Evidência nos Dados | O que significa na prática |
|---|---|---|
| **1. Muitas ofertas, poucos alunos** | EAD responde por **95,4% dos registros** e declara 341 mil vagas, mas concentra apenas **42,0% das matrículas**. O presencial tem **4,6% das ofertas** e reúne **58,0% dos alunos**. | Mais ofertas e vagas declaradas não garantem alunos matriculados. |
| **2. Alunos do EAD hiper-concentrados** | **31 das 1.565 ofertas EAD** reúnem metade de todos os alunos. **427 ofertas (27,3%) não têm nenhum aluno matriculado**. Em 70 municípios, nenhum aluno cursa TI. | Poucas ofertas de grande porte sustentam o EAD, e centenas de ofertas de TIC ficam sem nenhum aluno. |
| **3. Presencial concentrado em sedes de grande escala** | **43 sedes com mais de 100 matrículas** concentram 89,7% dos alunos presenciais. Média de **172,6 matrículas por sede** contra **6,1 por oferta EAD**. | As duas modalidades operam em escalas e modelos logísticos totalmente distintos. |
| **4. Concentração geográfica no Sudeste** | **85,5% das matrículas** estão no Sudeste e **83,9% no estado de São Paulo**. As regiões Nordeste e Sul só contam com EAD e somam menos de 3% dos alunos. | A abrangência nacional da UNIP é muito mais ampla na oferta cadastral do que nos alunos reais. |
| **5. Conclusão menor no EAD** | Razão de **20,0% de concluintes por ingressante** no EAD contra **24,9% no presencial**. Em Ciência da Computação (EAD), apenas **1,8%** dos matriculados se formaram em 2024. | Vale acompanhar a permanência e a conclusão no EAD. Como o Censo não acompanha turmas, esses números não medem evasão. |

---

## 💡 Quatro Recomendações Estratégicas para a UNIP

1. **Revisar ofertas sem matrículas:** Avaliar as 427 ofertas de TIC sem nenhum aluno e decidir se cada uma é mantida, unida a outra ou fortalecida com ações de captação.
2. **Acompanhar permanência no EAD:** Focar especialmente no curso de Ciência da Computação, estruturando suporte pedagógico e tutoria para elevar a taxa de conclusão.
3. **Avaliar oportunidades fora do Sudeste:** Estudar o crescimento no Nordeste e no Sul, onde a UNIP não tem sede presencial e o EAD é o único caminho, a partir das cidades que já reúnem alunos.
4. **Descentralizar o registro de vagas e inscritos:** Passar a registrar vagas e candidatos por polo (hoje só presentes no agregado nacional do Inep), permitindo análises locais de demanda real.

---

## 📁 Estrutura do Repositório

```
Dados--mackenzie/
├── README.md                                  <- Apresentação geral, achados e link do vídeo
├── data/
│   ├── dicionario_dados.md                    <- Dicionário e metadados das 18 variáveis
│   ├── unip_tic_completo.csv                  <- Recorte UNIP TIC (223 colunas, 1.651 linhas)
│   └── unip_tic_variaveis_selecionadas.csv    <- Base tratada com 18 variáveis analíticas
├── docs/
│   ├── A1_Projeto_Aplicado_Etapa1.docx/.pdf             <- Entrega da Etapa 1 (Definição e Contexto)
│   ├── A2_Projeto_Aplicado_Etapa2_EDA.docx/.pdf         <- Entrega da Etapa 2 (Exploratória e Pipeline)
│   ├── A3_Projeto_Aplicado_Etapa3_Storytelling.docx/.pdf<- Entrega da Etapa 3 (Storytelling e Métricas)
│   ├── A4_Projeto_Aplicado_Documento_Final.docx/.pdf   <- Documento Final Consolidado (Etapas 1 a 4)
│   └── Video_final_UNIP_Presencial_x_EAD_Etapa_4.pptx  <- Slides do vídeo, com a fala de cada cena nas anotações
└── src/
    ├── analise_exploratoria_unip_tic.ipynb    <- Notebook com EDA completa (Etapa 2)
    ├── storytelling_etapa3.ipynb              <- Notebook com as análises das Etapas 3 e 4 e os gráficos do relatório
    ├── graficos_slides_etapa4.py              <- Script que gera os gráficos dos slides do vídeo
    ├── fig_*.png                              <- Figuras geradas para o relatório
    └── slide*.png                             <- Gráficos usados nos slides do vídeo
```

---

## ⚙️ Reprodutibilidade da Análise

Para clonar e reproduzir o ambiente localmente:

```bash
# Clonar o repositório
git clone https://github.com/rusivelf/Dados--mackenzie.git
cd Dados--mackenzie

# Criar ambiente virtual
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Linux/Mac

# Instalar dependências
pip install pandas numpy matplotlib seaborn scipy jupyter
```

Depois, abra a pasta `src/` no Jupyter e execute os notebooks de cima para baixo. Eles leem `../data/unip_tic_variaveis_selecionadas.csv` e salvam os gráficos na própria pasta `src/`. Para refazer os gráficos dos slides, rode `python graficos_slides_etapa4.py` dentro de `src/`.

---

## ✅ Etapas do projeto

- [x] **Etapa 1:** metas e milestones (organização, contexto, problema, objetivos, dados e cronograma)
- [x] **Etapa 2:** análise exploratória em Python e proposta do produto analítico
- [x] **Etapa 3:** principais achados e esboço do Data Storytelling
- [x] **Etapa 4:** vídeo final e documento final com todas as etapas

---

## 📜 Declaração de Uso Ético de IA

Seguindo as diretrizes acadêmicas da Universidade Presbiteriana Mackenzie, o grupo declara que utilizou ferramentas de inteligência artificial de forma consciente, crítica e orientada à produtividade. A IA foi empregada como suporte na revisão textual, verificação de consistência estatística e roteirização. Todas as análises, interpretações pedagógicas, gravações de voz e decisões analíticas foram concebidas, validadas e aprovadas pelos integrantes do Grupo 6.
