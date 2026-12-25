# Guangyao Yin's Codex Skills

This repository is a central index for Codex skills maintained by Guangyao Yin. It follows the general idea of `lovstudio/skills`: individual skills usually live in separate repositories, and some may live under this repository's `skills/` directory. This repository provides a unified catalog, installation commands, and a machine-readable manifest.

## Quick Install

Choose a skill and run its install command:

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo GuangyaoYin/<repo-name> \
  --path <skill-path>
```

Restart Codex after installation.

## Skills

| Skill | Purpose | Repository | Path |
| --- | --- | --- | --- |
| `scientific-figure-designer` | Design scientific plots, 3D views, mechanism schematics, and multi-panel figures with evidence-aware layouts, consistent visual encodings, reproducible styling, and export checks. | [`skills`](https://github.com/GuangyaoYin/skills/tree/main/skills/scientific-figure-designer) | `skills/scientific-figure-designer` |
| `data-locflow` | Research-area-independent LOC-FLOW guidance, project templates, input/catalog checks, magnitude and uncertainty specifications, and figure planning; scientific backends require integration. | [`skills`](https://github.com/GuangyaoYin/skills/tree/main/skills/data-locflow) | `skills/data-locflow` |
| `research-ppt` | Create editable research and paper-reading decks with optional local/web background literature and source figures, grill-me scientific-question interviews, and joint slide planning. | [`skills`](https://github.com/GuangyaoYin/skills/tree/main/skills/research-ppt) | `skills/research-ppt` |
| `nsfc-project-review` | Batch review NSFC proposal PDFs and generate formal Chinese communication-review comments, grades, and funding recommendations. | [`skill-nsfc-project-review`](https://github.com/GuangyaoYin/skill-nsfc-project-review) | `.` |
| `paper2pdf` | Format academic manuscripts into journal-style DOCX/PDF layouts using journal templates, publisher guidelines, sample PDFs, or SciSpace links. | [`skill-paper2pdf`](https://github.com/GuangyaoYin/skill-paper2pdf) | `paper2pdf` |
| `review-response-docx` | Draft point-by-point reviewer responses and create formatted response letters, marked revised manuscripts, and clean versions. | [`skill-review-response-docx`](https://github.com/GuangyaoYin/skill-review-response-docx) | `review-response-docx` |
| `skill-endnote-research` | Search a local EndNote library from a research idea, collect matching PDFs, and generate a literature-review folder. | [`skill-endnote-research`](https://github.com/GuangyaoYin/skill-endnote-research) | `.` |
| `earthquake-mc` | Estimate earthquake catalog completeness magnitude Mc with normalized cumulative occurrence curves, threshold diagnostics, and reproducible reports. | [`skills`](https://github.com/GuangyaoYin/skills) | `skills/earthquake-mc` |
| `improve-journal-acceptance` | Audit manuscript submission packages from an editor's perspective, covering title, abstract, cover letter, figures, reviewers, resubmission, and transfers. | [`skills`](https://github.com/GuangyaoYin/skills) | `skills/improve-journal-acceptance` |
| `academic-introduction-polisher` | Polish, translate, and structure academic Introductions with calibrated claims and clear research gaps. | [`skills`](https://github.com/GuangyaoYin/skills/tree/main/skills/academic-introduction-polisher) | `skills/academic-introduction-polisher` |
| `academic-discussion-polisher` | Polish, translate, and structure academic Discussions around evidence, mechanisms, alternatives, and limitations. | [`skills`](https://github.com/GuangyaoYin/skills/tree/main/skills/academic-discussion-polisher) | `skills/academic-discussion-polisher` |
| `skillscreator` | Turn task ideas, examples, workflows, documents, webpages, or repositories into reusable GitHub-ready Codex skills. | [`skill-skillscreator`](https://github.com/GuangyaoYin/skill-skillscreator) | `skillscreator` |

## Data Loc-Flow installation

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo GuangyaoYin/skills --path skills/data-locflow
```

Includes generic workflow references, templates, and management checks. Scientific backends still require integration and validation. [Download the ZIP package](dist/data-locflow-skill.zip).

## Research PPT installation

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo GuangyaoYin/skills --path skills/research-ppt
```

See [research-ppt](skills/research-ppt/README.en.md) for background research, interview dependencies, and usage.

## Scientific Figure Designer installation

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo GuangyaoYin/skills --path skills/scientific-figure-designer
```

Figures use English labels in Arial by default, with 15 pt bold Arial panel labels. The skill uses GMT 6 for geoscience maps and Matplotlib for waveforms, spectra, fitted curves, and statistical plots. It exports figures in PNG format only. The package includes five reference figure analyses, plotting guides, and an optional Matplotlib styling helper. Automatic skill selection is enabled.

## Manifest

See [`skills.yaml`](skills.yaml) for a machine-readable catalog.

## Maintenance Notes

- Keep each skill in its own repository for independent installation and versioning.
- Ensure every `SKILL.md` has clear `name` and `description` frontmatter.
- Document local-path, private-data, or environment-specific assumptions clearly.
- Avoid personal manuscript details, real author lists, unpublished projects, or sensitive material in public examples.
- Do not fabricate references, line numbers, experiments, results, or journal requirements.
